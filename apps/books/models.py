
from django.core.validators import MinValueValidator
from django.db import models
from django.core.exceptions import ValidationError
from django.conf import settings

from apps.libraries.models import Library

class Book(models.Model):

    title = models.CharField(max_length=255)

    author = models.CharField(max_length=200)

    isbn = models.CharField(
        max_length=13,
        unique=True
    )

    publisher = models.CharField(
        max_length=200,
        blank=True
    )

    category = models.CharField(
        max_length=100
    )

    description = models.TextField(
        blank=True
    )

    cover_image = models.URLField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title

class LibraryBook(models.Model):

    library = models.ForeignKey(
        Library,
        on_delete=models.CASCADE,
        related_name="inventory"
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name="library_listings"
    )

    total_quantity = models.PositiveIntegerField(
        default=1
    )

    available_quantity = models.PositiveIntegerField(
        default=1
    )

    rental_price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    rental_duration_days = models.PositiveIntegerField(
        default=7
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def clean(self):
        super().clean()

        if self.available_quantity > self.total_quantity:
            raise ValidationError(
                "Available quantity cannot exceed total quantity."
            )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["library", "book"],
                name="unique_book_per_library"
            )
        ]

    def __str__(self):
        return f"{self.book.title} - {self.library.name}"

class DigitalBook(models.Model):

    class SellerType(models.TextChoices):
        LIBRARY = "LIBRARY", "Library"
        BOOKHUB = "BOOKHUB", "BookHub"

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name="digital_editions"
    )

    seller_type = models.CharField(
        max_length=10,
        choices=SellerType.choices,
        default=SellerType.LIBRARY
    )

    library = models.ForeignKey(
        Library,
        on_delete=models.CASCADE,
        related_name="digital_books",
        null=True,
        blank=True
    )

    digital_file = models.FileField(
        upload_to="digital_books/"
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    is_available = models.BooleanField(default=True)

    license_reference = models.CharField(
        max_length=150,
        blank=True
    )

    license_expiry = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        super().clean()

        if self.seller_type == self.SellerType.LIBRARY and not self.library_id:
            raise ValidationError({
                "library": "Select a library for a library-owned listing."
            })

        if self.seller_type == self.SellerType.BOOKHUB and self.library_id:
            raise ValidationError({
                "library": "BookHub-owned listings must not be linked to a library."
            })

    def __str__(self):
        return f"{self.book.title} - {self.get_seller_type_display()}"

class Rental(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        ACCEPTED = "ACCEPTED", "Accepted"
        REJECTED = "REJECTED", "Rejected"
        READY = "READY", "Ready for collection"
        OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY", "Out for delivery"
        ACTIVE = "ACTIVE", "Active"
        RETURN_REQUESTED = "RETURN_REQUESTED", "Return requested"
        RETURNED = "RETURNED", "Returned"
        CANCELLED = "CANCELLED", "Cancelled"

    class PaymentStatus(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"
        REFUNDED = "REFUNDED", "Refunded"

    class FulfilmentMethod(models.TextChoices):
        DELIVERY = "DELIVERY", "Home Delivery"
        PICKUP = "PICKUP", "Self Pickup"

    reader = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="rentals"
    )

    library = models.ForeignKey(
        Library,
        on_delete=models.CASCADE,
        related_name="rentals"
    )

    library_book = models.ForeignKey(
        LibraryBook,
        on_delete=models.PROTECT,
        related_name="rentals"
    )

    # Save the price and duration at the time of booking.
    rental_price = models.DecimalField(max_digits=8, decimal_places=2)
    rental_duration_days = models.PositiveIntegerField()

    fulfilment_method = models.CharField(
        max_length=10,
        choices=FulfilmentMethod.choices
    )

    reader_name = models.CharField(max_length=150)
    reader_mobile = models.CharField(max_length=20)

    # Used for home delivery.
    delivery_address = models.TextField(blank=True)

    requested_datetime = models.DateTimeField()
    requested_time_slot = models.CharField(max_length=20)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    payment_status = models.CharField(
        max_length=10,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        super().clean()

        if (
            self.library_book_id
            and self.library_id
            and self.library_book.library_id != self.library_id
        ):
            raise ValidationError(
                "The selected book listing does not belong to this library."
            )

        if (
            self.fulfilment_method == self.FulfilmentMethod.DELIVERY
            and not self.delivery_address
        ):
            raise ValidationError({
                "delivery_address": "Enter a delivery address."
            })

    def __str__(self):
        return f"{self.library_book.book.title} - {self.reader.username}"


class RentalNotification(models.Model):

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="rental_notifications"
    )

    rental = models.ForeignKey(
        Rental,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    title = models.CharField(max_length=150)

    message = models.TextField()

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.recipient.username}"


class DigitalPurchase(models.Model):

    class PaymentStatus(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"
        FAILED = "FAILED", "Failed"
        REFUNDED = "REFUNDED", "Refunded"

    reader = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="digital_purchases"
    )

    digital_book = models.ForeignKey(
        DigitalBook,
        on_delete=models.PROTECT,
        related_name="purchases"
    )

    # Save the selling price at the time of purchase.
    purchase_price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    payment_status = models.CharField(
        max_length=10,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING
    )

    payment_reference = models.CharField(
        max_length=100,
        blank=True
    )

    purchased_at = models.DateTimeField(
        auto_now_add=True
    )

    paid_at = models.DateTimeField(
        null=True,
        blank=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-purchased_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["reader", "digital_book"],
                name="unique_reader_digital_purchase"
            )
        ]

    def __str__(self):
        return f"{self.reader.username} - {self.digital_book.book.title}"

from django.contrib import admin

from .models import (
    Book,
    LibraryBook,
    DigitalBook,
    DigitalPurchase,
    Rental,
)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "author",
        "isbn",
        "category",
        "publisher",
    )

    search_fields = (
        "title",
        "author",
        "isbn",
    )

    list_filter = (
        "category",
        "publisher",
    )


@admin.register(LibraryBook)
class LibraryBookAdmin(admin.ModelAdmin):

    list_display = (
        "book",
        "library",
        "total_quantity",
        "available_quantity",
        "rental_price",
        "rental_duration_days",
    )

    search_fields = (
        "book__title",
        "library__name",
    )

    list_filter = (
        "library",
        "book__category",
    )

@admin.register(DigitalBook)
class DigitalBookAdmin(admin.ModelAdmin):

    list_display = (
        "book",
        "library",
        "price",
        "is_available",
        "license_expiry",
    )

    search_fields = (
        "book__title",
        "library__name",
    )

    list_filter = (
        "seller_type",
        "is_available",
        
    )

@admin.register(Rental)
class RentalAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "reader",
        "library",
        "library_book",
        "fulfilment_method",
        "requested_datetime",
        "requested_time_slot",
        "status",
        "payment_status",
    )

    search_fields = (
        "reader__username",
        "reader_name",
        "library__name",
        "library_book__book__title",
    )

    list_filter = (
        "status",
        "payment_status",
        "fulfilment_method",
        "library",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


@admin.register(DigitalPurchase)
class DigitalPurchaseAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "reader",
        "digital_book",
        "purchase_price",
        "payment_status",
        "purchased_at",
        "paid_at",
    )

    search_fields = (
        "reader__username",
        "digital_book__book__title",
        "payment_reference",
    )

    list_filter = (
        "payment_status",
        "purchased_at",
    )

    readonly_fields = (
        "purchased_at",
        "updated_at",
        "paid_at",
    )

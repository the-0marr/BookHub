
from django import forms
from django.db import models

from .models import LibraryBook

from apps.libraries.models import Library

class AddBookForm(forms.Form):

    class BookType(models.TextChoices):
        PHYSICAL = "PHYSICAL", "Physical Book"
        DIGITAL = "DIGITAL", "Digital Book"
        BOTH = "BOTH", "Both Physical and Digital"

    # Book information
    title = forms.CharField(max_length=255)
    author = forms.CharField(max_length=200)
    isbn = forms.CharField(max_length=13)
    publisher = forms.CharField(max_length=200, required=False)
    category = forms.CharField(max_length=100)
    description = forms.CharField(widget=forms.Textarea, required=False)
    cover_image = forms.URLField(required=False)

    book_type = forms.ChoiceField(
        choices=BookType.choices,
        initial=BookType.PHYSICAL
    )

    library = forms.ModelChoiceField(
    queryset=Library.objects.none(),
    required=False,
    empty_label="Select a library"
)

    # Physical inventory
    total_quantity = forms.IntegerField(min_value=1, required=False)
    available_quantity = forms.IntegerField(min_value=0, required=False)
    rental_price = forms.DecimalField(
        max_digits=8, decimal_places=2, min_value=0, required=False
    )
    rental_duration_days = forms.IntegerField(
        min_value=1, initial=7, required=False
    )

    # Digital listing
    digital_file = forms.FileField(required=False)
    digital_price = forms.DecimalField(
        max_digits=8, decimal_places=2, min_value=0, required=False
    )
    license_reference = forms.CharField(max_length=150, required=False)
    license_expiry = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date"})
    )

    def clean_isbn(self):
        isbn = self.cleaned_data["isbn"].replace("-", "").replace(" ", "")
        if not isbn.isdigit() or len(isbn) not in (10, 13):
            raise forms.ValidationError(
                "Enter a valid 10-digit or 13-digit ISBN."
            )
        return isbn

    def clean(self):
        cleaned_data = super().clean()
        book_type = cleaned_data.get("book_type")

        if book_type in ("PHYSICAL", "BOTH"):
            total = cleaned_data.get("total_quantity")
            available = cleaned_data.get("available_quantity")

            if total is None:
                self.add_error("total_quantity", "Enter total quantity.")

            if available is None:
                self.add_error(
                    "available_quantity", "Enter available quantity."
                )

            if total is not None and available is not None:
                if available > total:
                    self.add_error(
                        "available_quantity",
                        "Available quantity cannot exceed total quantity."
                    )

            if cleaned_data.get("rental_price") is None:
                self.add_error("rental_price", "Enter rental price.")

        if book_type in ("DIGITAL", "BOTH"):
            if not cleaned_data.get("digital_file"):
                self.add_error("digital_file", "Upload the digital book file.")

            if cleaned_data.get("digital_price") is None:
                self.add_error("digital_price", "Enter digital selling price.")

            if not cleaned_data.get("license_reference"):
                self.add_error(
                    "license_reference",
                    "Enter the digital distribution license reference."
                )

        return cleaned_data

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        if user and user.role == "LIBRARY_ADMIN":
            self.fields["library"].queryset = Library.objects.filter(
                owner=user
            )

        if user and user.role == "SUPER_ADMIN":
            self.fields["book_type"].choices = [
                ("DIGITAL", "Digital Book")
            ]


class InventoryEditForm(forms.ModelForm):

    class Meta:
        model = LibraryBook
        fields = [
            "total_quantity",
            "available_quantity",
            "rental_price",
            "rental_duration_days",
        ]
        widgets = {
            "rental_price": forms.NumberInput(attrs={"step": "0.01"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        total = cleaned_data.get("total_quantity")
        available = cleaned_data.get("available_quantity")

        if total is not None and available is not None:
            if available > total:
                self.add_error(
                    "available_quantity",
                    "Available quantity cannot exceed total quantity."
                )

        return cleaned_data

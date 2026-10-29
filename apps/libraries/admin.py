from django.contrib import admin
from .models import Library


@admin.register(Library)
class LibraryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "owner",
        "email",
        "city",
        "state",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "city",
        "owner__username",
    )

    list_filter = (
        "city",
        "state",
    )
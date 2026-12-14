
from django.urls import path
from . import views

app_name = "digital_marketplace"

urlpatterns = [
    path("", views.digital_marketplace, name="home"),

    path(
        "book/<int:digital_book_id>/",
        views.digital_book_detail,
        name="detail"
    ),

    path(
    "book/<int:digital_book_id>/purchase/",
    views.purchase_digital_book,
    name="purchase"
    ),

    path(
    "my-books/",
    views.my_digital_books,
    name="my_books"
    ),

    path(
    "book/<int:digital_book_id>/read/",
    views.read_digital_book,
    name="read_book"
    ),
]

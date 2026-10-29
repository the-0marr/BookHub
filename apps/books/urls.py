from django.urls import path
from . import views

urlpatterns = [
    path("add/", views.add_book, name="add_book"),
    path("search/", views.book_search, name="book_search"),
    path("rentals/create/", views.create_rental, name="create_rental"),
]
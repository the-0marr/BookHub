from django.urls import path
from . import views

urlpatterns = [
    path("add/", views.add_book, name="add_book"),
    path("search/", views.book_search, name="book_search"),

    path("rentals/create/", views.create_rental, name="create_rental"),

    path(
        "rentals/<int:rental_id>/accept/",
        views.accept_rental,
        name="accept_rental"
    ),

    path(
        "rentals/<int:rental_id>/reject/",
        views.reject_rental,
        name="reject_rental"
    ),

    path(
        "rentals/<int:rental_id>/cancel/",
        views.cancel_rental,
        name="cancel_rental"
    ),

    path(
        "rentals/<int:rental_id>/request-return/",
        views.request_rental_return,
        name="request_rental_return"
    ),

    path(
        "rentals/<int:rental_id>/dispatch/",
        views.dispatch_rental,
        name="dispatch_rental"
    ),

    path(
        "rentals/<int:rental_id>/confirm-handover/",
        views.confirm_rental_handover,
        name="confirm_rental_handover"
    ),

    path(
        "rentals/<int:rental_id>/confirm-return/",
        views.confirm_rental_return,
        name="confirm_rental_return"
    ),


    path(
        "rentals/<int:rental_id>/mark-paid/",
        views.mark_rental_paid,
        name="mark_rental_paid"
    ),



    path("inventory/", views.inventory_list, name="inventory_list"),
    
    path(
        "inventory/<int:listing_id>/edit/",
        views.edit_inventory,
        name="edit_inventory"
    ),
    path(
        "inventory/<int:listing_id>/delete/",
        views.delete_inventory,
        name="delete_inventory"
    ),
]
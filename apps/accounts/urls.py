from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.user_login, name="login"),
    path("register/", views.reader_register, name="reader_register"),
    path("logout/", views.user_logout, name="logout"),
    path("dashboard/", views.reader_dashboard, name="reader_dashboard"),
    path("rentals/", views.reader_rentals, name="reader_rentals"),
]
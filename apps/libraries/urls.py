from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register_library, name="register_library"),
    path("dashboard/", views.library_dashboard, name="library_dashboard"),
]
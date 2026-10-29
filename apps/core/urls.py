from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path(
        "reader/dashboard/",
        views.reader_dashboard,
        name="reader_dashboard"
    ),
]
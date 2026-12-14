
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import ReaderRegistrationForm
from apps.books.models import Rental


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            if user.role == "LIBRARY_ADMIN":
                return redirect("library_dashboard")

            elif user.role == "SUPER_ADMIN":
                return redirect("/admin/")

            else:
                # Readers go to the original Reader Dashboard.
                return redirect("reader_dashboard")

        return render(
            request,
            "accounts/login.html",
            {"error": "Invalid username or password."}
        )

    return render(request, "accounts/login.html")


def reader_register(request):
    if request.method == "POST":
        form = ReaderRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your reader account has been created successfully!"
            )

            return redirect("login")

    else:
        form = ReaderRegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )


def user_logout(request):
    if request.method == "POST":
        logout(request)

        messages.success(
            request,
            "You have been logged out successfully."
        )

        return redirect("home")

    return redirect("home")


@login_required
def reader_dashboard(request):
    if request.user.role != "CUSTOMER":
        return redirect("home")

    rentals = Rental.objects.filter(
        reader=request.user
    ).select_related(
        "library",
        "library_book__book"
    ).order_by("-created_at")

    from apps.recommendations.ml_engine import get_reader_recommendations

    recommended_books = get_reader_recommendations(
        request.user,
        limit=10
    )

    context = {
        "rentals": rentals,
        "rental_count": rentals.count(),

        "active_rental_count": rentals.filter(
            status__in=[
                Rental.Status.ACCEPTED,
                Rental.Status.READY,
                Rental.Status.OUT_FOR_DELIVERY,
                Rental.Status.ACTIVE,
            ]
        ).count(),

        "pending_rental_count": rentals.filter(
            status=Rental.Status.PENDING
        ).count(),

        "recommended_books": recommended_books,
    }

    return render(
        request,
        "reader/dashboard.html",
        context
    )


@login_required
def reader_rentals(request):

    if request.user.role != "CUSTOMER":
        return redirect("home")

    return redirect("reader_dashboard")


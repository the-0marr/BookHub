from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.db import transaction
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Library


from .forms import LibraryOwnerCreationForm, LibraryForm
from apps.books.models import LibraryBook, Rental


User = get_user_model()


def register_library(request):

    if request.method == "POST":

        user_form = LibraryOwnerCreationForm(request.POST)
        library_form = LibraryForm(request.POST)

        if user_form.is_valid() and library_form.is_valid():

            with transaction.atomic():

                user = user_form.save(commit=False)
                user.role = User.Role.LIBRARY_ADMIN
                user.save()

                library = library_form.save(commit=False)
                library.owner = user
                library.save()

            login(request, user)

            messages.success(
                request,
                "Your library has been registered successfully!"
            )

            return redirect("home")

    else:
        user_form = LibraryOwnerCreationForm()
        library_form = LibraryForm()

    context = {
        "user_form": user_form,
        "library_form": library_form,
    }

    return render(request, "libraries/register.html", context)

@login_required
def library_dashboard(request):

    if request.user.role != "LIBRARY_ADMIN":
        return redirect("home")

    libraries = Library.objects.filter(owner=request.user)

    inventory = LibraryBook.objects.filter(library__in=libraries)

    rental_requests = Rental.objects.filter(
        library__in=libraries
    ).select_related(
        "reader", "library", "library_book__book"
    ).order_by("-created_at")

    context = {
        "libraries": libraries,
        "book_count": inventory.count(),
        "copy_count": sum(
            item.total_quantity for item in inventory
        ),
        "rental_requests": rental_requests,
        "pending_rental_count": rental_requests.count(),
    }

    return render(
        request,
        "libraries/dashboard.html",
        context
    )
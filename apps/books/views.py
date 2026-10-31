
from datetime import datetime

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from apps.libraries.models import Library
from .models import Book, LibraryBook, DigitalBook, Rental
from .forms import AddBookForm

from django.views.decorators.http import require_POST
from django.db.models import F
from .forms import AddBookForm, InventoryEditForm


@login_required
def add_book(request):

    if request.user.role != "LIBRARY_ADMIN":
        return redirect("home")

    library = get_object_or_404(
        Library,
        owner=request.user
    )

    if request.method == "POST":

        form = AddBookForm(request.POST, request.FILES)

        if form.is_valid():

            data = form.cleaned_data

            try:
                with transaction.atomic():

                    book, created = Book.objects.get_or_create(
                        isbn=data["isbn"],
                        defaults={
                            "title": data["title"],
                            "author": data["author"],
                            "publisher": data["publisher"],
                            "category": data["category"],
                            "description": data["description"],
                            "cover_image": data["cover_image"],
                        }
                    )

                    if data["book_type"] in ("PHYSICAL", "BOTH"):

                        library_book = LibraryBook(
                            library=library,
                            book=book,
                            total_quantity=data["total_quantity"],
                            available_quantity=data["available_quantity"],
                            rental_price=data["rental_price"],
                            rental_duration_days=data["rental_duration_days"],
                        )

                        library_book.full_clean()
                        library_book.save()

                    if data["book_type"] in ("DIGITAL", "BOTH"):

                        digital_book = DigitalBook(
                            book=book,
                            seller_type=DigitalBook.SellerType.LIBRARY,
                            library=library,
                            digital_file=data["digital_file"],
                            price=data["digital_price"],
                            license_reference=data["license_reference"],
                            license_expiry=data["license_expiry"],
                        )

                        digital_book.full_clean()
                        digital_book.save()

                messages.success(
                    request,
                    "Book successfully added to your library!"
                )

                return redirect("library_dashboard")

            except ValidationError as error:
                form.add_error(None, error)

    else:
        form = AddBookForm()

    return render(
        request,
        "books/add_book.html",
        {"form": form}
    )


def book_search(request):

    query = request.GET.get("q", "").strip()

    books = Book.objects.none()

    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query)
        ).prefetch_related(
            "library_listings__library"
        ).distinct()

    context = {
        "books": books,
        "query": query,
    }

    return render(request, "books/search_results.html", context)


@login_required
def create_rental(request):

    if request.method != "POST":
        return JsonResponse({
            "success": False,
            "message": "Invalid request method."
        }, status=405)

    listing_id = request.POST.get("listing_id")
    fulfilment_method = request.POST.get("fulfilment_method")
    reader_name = request.POST.get("reader_name", "").strip()
    reader_mobile = request.POST.get("reader_mobile", "").strip()
    delivery_address = request.POST.get("delivery_address", "").strip()
    requested_date = request.POST.get("requested_date")
    requested_time_slot = request.POST.get("requested_time_slot")

    # Validate required information.
    if not all([
        listing_id,
        fulfilment_method,
        reader_name,
        reader_mobile,
        requested_date,
        requested_time_slot,
    ]):
        return JsonResponse({
            "success": False,
            "message": "Please complete all required rental details."
        }, status=400)

    if fulfilment_method not in ["DELIVERY", "PICKUP"]:
        return JsonResponse({
            "success": False,
            "message": "Invalid fulfilment method."
        }, status=400)

    if fulfilment_method == "DELIVERY" and not delivery_address:
        return JsonResponse({
            "success": False,
            "message": "Please enter your delivery address."
        }, status=400)

    try:
        listing = get_object_or_404(
            LibraryBook.objects.select_related("library", "book"),
            id=int(listing_id)
        )

        requested_date_obj = datetime.strptime(
            requested_date,
            "%Y-%m-%d"
        ).date()

        if requested_date_obj < timezone.localdate():
            return JsonResponse({
                "success": False,
                "message": "Please choose today or a future date."
            }, status=400)

        with transaction.atomic():

            rental = Rental(
                reader=request.user,
                library=listing.library,
                library_book=listing,
                rental_price=listing.rental_price,
                rental_duration_days=listing.rental_duration_days,
                fulfilment_method=fulfilment_method,
                reader_name=reader_name,
                reader_mobile=reader_mobile,
                delivery_address=delivery_address,
                requested_datetime=timezone.make_aware(
                    datetime.combine(
                        requested_date_obj,
                        datetime.min.time()
                    )
                ),
                requested_time_slot=requested_time_slot,
            )

            rental.full_clean()
            rental.save()

        return JsonResponse({
            "success": True,
            "message": "Your rental request has been submitted successfully!"
        })

    except (ValueError, ValidationError):
        return JsonResponse({
            "success": False,
            "message": "Invalid rental details. Please try again."
        }, status=400)

@login_required
@require_POST
def accept_rental(request, rental_id):

    if request.user.role != "LIBRARY_ADMIN":
        return JsonResponse({
            "success": False,
            "message": "You are not authorized."
        }, status=403)

    with transaction.atomic():

        rental = get_object_or_404(
            Rental.objects.select_for_update(),
            id=rental_id,
            library__owner=request.user,
            status=Rental.Status.PENDING
        )

        updated = LibraryBook.objects.filter(
            id=rental.library_book_id,
            available_quantity__gt=0
        ).update(
            available_quantity=F("available_quantity") - 1
        )

        if updated == 0:
            messages.error(
                request,
                "No copies are currently available."
            )
            return redirect("library_dashboard")

        rental.status = Rental.Status.ACCEPTED
        rental.save(update_fields=["status", "updated_at"])

    messages.success(
        request,
        "Rental request accepted successfully!"
    )

    return redirect("library_dashboard")


@login_required
@require_POST
def reject_rental(request, rental_id):

    if request.user.role != "LIBRARY_ADMIN":
        return JsonResponse({
            "success": False,
            "message": "You are not authorized."
        }, status=403)

    rental = get_object_or_404(
        Rental,
        id=rental_id,
        library__owner=request.user,
        status=Rental.Status.PENDING
    )

    rental.status = Rental.Status.REJECTED
    rental.save(update_fields=["status", "updated_at"])

    return JsonResponse({
        "success": True,
        "message": "Rental request rejected."
    })

@login_required
@require_POST
def cancel_rental(request, rental_id):
    if request.user.role != "CUSTOMER":
        return redirect("home")

    rental = get_object_or_404(
        Rental,
        id=rental_id,
        reader=request.user,
        status=Rental.Status.PENDING
    )

    rental.status = Rental.Status.CANCELLED
    rental.save(update_fields=["status", "updated_at"])

    messages.success(
        request,
        "Your rental request has been cancelled successfully."
    )

    return redirect("reader_rentals")

@login_required
def inventory_list(request):
    if request.user.role != "LIBRARY_ADMIN":
        return redirect("home")

    libraries = Library.objects.filter(owner=request.user)
    selected_library_id = request.GET.get("library")

    selected_library = libraries.filter(
        id=selected_library_id
    ).first() if selected_library_id else libraries.first()

    inventory = LibraryBook.objects.none()

    if selected_library:
        inventory = LibraryBook.objects.filter(
            library=selected_library
        ).select_related("book").order_by("book__title")

    return render(request, "books/inventory_list.html", {
        "libraries": libraries,
        "selected_library": selected_library,
        "inventory": inventory,
    })


@login_required
@require_POST
def edit_inventory(request, listing_id):
    if request.user.role != "LIBRARY_ADMIN":
        return redirect("home")

    listing = get_object_or_404(
        LibraryBook,
        id=listing_id,
        library__owner=request.user
    )

    form = InventoryEditForm(request.POST, instance=listing)

    if form.is_valid():
        form.save()
        messages.success(request, "Inventory updated successfully.")
    else:
        messages.error(request, "Please check the inventory details.")

    return redirect(
        f"{redirect('inventory_list').url}?library={listing.library_id}"
    )


@login_required
@require_POST
def delete_inventory(request, listing_id):
    if request.user.role != "LIBRARY_ADMIN":
        return redirect("home")

    listing = get_object_or_404(
        LibraryBook,
        id=listing_id,
        library__owner=request.user
    )

    library_id = listing.library_id

    if listing.rentals.exists():
        messages.error(
            request,
            "This listing has rental history and cannot be deleted."
        )
    else:
        listing.delete()
        messages.success(
            request,
            "Book listing removed from inventory."
        )

    return redirect(f"/books/inventory/?library={library_id}")
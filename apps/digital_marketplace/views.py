from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from decimal import Decimal
import uuid
import mimetypes

from django.http import FileResponse, Http404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from django.utils import timezone

from apps.books.models import DigitalBook, DigitalPurchase
from apps.accounts.models import User



def digital_marketplace(request):
    today = timezone.localdate()

    digital_books = DigitalBook.objects.filter(
        is_available=True
    ).filter(
        Q(license_expiry__isnull=True) |
        Q(license_expiry__gte=today)
    ).select_related(
        "book",
        "library"
    ).order_by("-created_at")

    search_query = request.GET.get("q", "").strip()

    if search_query:
        digital_books = digital_books.filter(
            Q(book__title__icontains=search_query) |
            Q(book__author__icontains=search_query) |
            Q(book__category__icontains=search_query)
        )

    return render(
        request,
        "digital_marketplace/home.html",
        {
            "digital_books": digital_books,
            "search_query": search_query,
        }
    )



def digital_book_detail(request, digital_book_id):
    today = timezone.localdate()

    digital_book = get_object_or_404(
        DigitalBook.objects.select_related("book", "library").filter(
            is_available=True
        ).filter(
            Q(license_expiry__isnull=True) |
            Q(license_expiry__gte=today)
        ),
        id=digital_book_id
    )

    already_owned = False

    if request.user.is_authenticated and request.user.role == User.Role.CUSTOMER:
        already_owned = DigitalPurchase.objects.filter(
            reader=request.user,
            digital_book=digital_book,
            payment_status=DigitalPurchase.PaymentStatus.PAID
        ).exists()

    return render(
        request,
        "digital_marketplace/detail.html",
        {
            "digital_book": digital_book,
            "already_owned": already_owned,
        }
    )


@login_required
def purchase_digital_book(request, digital_book_id):
    if request.method != "POST":
        return redirect("digital_marketplace:home")

    if request.user.role != User.Role.CUSTOMER:
        return HttpResponseForbidden(
            "Only customers can purchase digital books."
        )

    today = timezone.localdate()

    with transaction.atomic():

        digital_book = get_object_or_404(
            DigitalBook.objects.select_for_update().filter(
                is_available=True
            ).filter(
                Q(license_expiry__isnull=True) |
                Q(license_expiry__gte=today)
            ),
            id=digital_book_id
        )

        purchase, created = DigitalPurchase.objects.get_or_create(
            reader=request.user,
            digital_book=digital_book,
            defaults={
                "purchase_price": digital_book.price,
                "payment_status": DigitalPurchase.PaymentStatus.PENDING,
            }
        )

        if purchase.payment_status == DigitalPurchase.PaymentStatus.PAID:
            messages.info(
                request,
                "You already own this digital book."
            )
            return redirect("digital_marketplace:my_books")

        # Temporary payment simulation for development.
        purchase.purchase_price = digital_book.price
        purchase.payment_status = DigitalPurchase.PaymentStatus.PAID
        purchase.payment_reference = f"BH-{uuid.uuid4().hex[:12].upper()}"
        purchase.paid_at = timezone.now()
        purchase.save()

    messages.success(
        request,
        "Digital book purchased successfully!"
    )

    return redirect("digital_marketplace:my_books")


@login_required
def my_digital_books(request):
    if request.user.role != User.Role.CUSTOMER:
        return HttpResponseForbidden(
            "Only customers can access their purchased books."
        )

    purchases = DigitalPurchase.objects.filter(
        reader=request.user,
        payment_status=DigitalPurchase.PaymentStatus.PAID
    ).select_related(
        "digital_book__book",
        "digital_book__library"
    ).order_by("-purchased_at")

    return render(
        request,
        "digital_marketplace/my_books.html",
        {
            "purchases": purchases,
        }
    )

@login_required
def read_digital_book(request, digital_book_id):

    if request.user.role != User.Role.CUSTOMER:
        return HttpResponseForbidden(
            "Only customers can access digital books."
        )

    # Verify that this customer has successfully paid.
    purchase = get_object_or_404(
        DigitalPurchase.objects.select_related(
            "digital_book__book"
        ).filter(
            reader=request.user,
            payment_status=DigitalPurchase.PaymentStatus.PAID,
            digital_book_id=digital_book_id
        )
    )

    digital_book = purchase.digital_book

    # Check current availability and licence.
    today = timezone.localdate()

    if not digital_book.is_available:
        raise Http404("This digital book is no longer available.")

    if (
        digital_book.license_expiry
        and digital_book.license_expiry < today
    ):
        raise Http404("The licence for this digital book has expired.")

    # Verify that the uploaded file exists.
    if not digital_book.digital_file:
        raise Http404("Digital file not found.")

    try:
        file_handle = digital_book.digital_file.open("rb")
    except (FileNotFoundError, ValueError, OSError):
        raise Http404("Digital file could not be opened.")

    content_type, _ = mimetypes.guess_type(
        digital_book.digital_file.name
    )

    response = FileResponse(
        file_handle,
        content_type=content_type or "application/octet-stream",
        as_attachment=False,
        filename=digital_book.digital_book.book.title
        if False else digital_book.book.title
    )

    response["X-Content-Type-Options"] = "nosniff"

    return response

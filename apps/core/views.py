from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.shortcuts import render, redirect


def home(request):
    return render(request, "home.html")


@login_required
def reader_dashboard(request):

    if request.user.role != "CUSTOMER":
        return redirect("home")

    return render(request, "reader/dashboard.html")
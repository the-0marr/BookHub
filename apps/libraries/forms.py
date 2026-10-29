from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import Library

User = get_user_model()


class LibraryOwnerCreationForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        help_texts = {
            "username": "",
        }


class LibraryForm(forms.ModelForm):

    class Meta:
        model = Library
        exclude = ("owner",)
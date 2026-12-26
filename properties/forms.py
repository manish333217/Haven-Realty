# Django forms used to validate and process user input.
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Property, PropertyInquiry, PropertyTour, Client, PROPERTY_TYPES, PROPERTY_STATUS

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        exclude = ["views", "created_at", "updated_at"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "address": forms.Textarea(attrs={"rows": 2}),
            "features": forms.Textarea(attrs={"rows": 2}),
        }

class InquiryForm(forms.ModelForm):
    class Meta:
        model = PropertyInquiry
        fields = ["name", "email", "phone", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 4})}

class TourForm(forms.ModelForm):
    class Meta:
        model = PropertyTour
        fields = ["name", "email", "phone", "preferred_date", "preferred_time", "message"]
        widgets = {
            "preferred_date": forms.DateInput(attrs={"type": "date"}),
            "preferred_time": forms.TimeInput(attrs={"type": "time"}),
            "message": forms.Textarea(attrs={"rows": 3}),
        }

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        if commit:
            user.save()
        return user

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        exclude = ["user", "created_at", "updated_at"]

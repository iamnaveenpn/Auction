# users/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import FishermanProfile, MerchantProfile, CustomerProfile

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ['username', 'email']

class FishermanProfileForm(forms.ModelForm):
    class Meta:
        model = FishermanProfile
        fields = ['boat_name', 'license_number', 'contact_phone']

class MerchantProfileForm(forms.ModelForm):
    class Meta:
        model = MerchantProfile
        fields = ['company_name', 'business_registration', 'contact_phone']

class CustomerProfileForm(forms.ModelForm):
    class Meta:
        model = CustomerProfile
        fields = ['business_name', 'contact_phone']
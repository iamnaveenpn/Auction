# users/models.py

from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class FishermanProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='fisherman_profile')
    boat_name = models.CharField(max_length=100)
    license_number = models.CharField(max_length=100, unique=True)
    contact_phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Fisherman: {self.user.username}"

class MerchantProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='merchant_profile')
    company_name = models.CharField(max_length=100)
    business_registration = models.CharField(max_length=100, unique=True)
    contact_phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Merchant: {self.user.username}"

class CustomerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer_profile')
    business_name = models.CharField(max_length=100, blank=True, help_text="e.g., Restaurant name")
    contact_phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Customer: {self.user.username}"
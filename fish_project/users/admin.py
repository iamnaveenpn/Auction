from django.contrib import admin
from .models import FishermanProfile, MerchantProfile, CustomerProfile

admin.site.register(FishermanProfile)
admin.site.register(MerchantProfile)
admin.site.register(CustomerProfile)
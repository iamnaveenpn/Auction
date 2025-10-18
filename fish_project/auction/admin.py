from django.contrib import admin
from .models import Catch, AuctionListing, Bid

admin.site.register(Catch)
admin.site.register(AuctionListing)
admin.site.register(Bid)
# auction/forms.py

from django import forms
from .models import Catch, AuctionListing, Bid

class CatchForm(forms.ModelForm):
    class Meta:
        model = Catch
        # Fisherman is set in the view, not by the form
        exclude = ['fisherman', 'is_available_for_auction']

class AuctionListingForm(forms.ModelForm):
    class Meta:
        model = AuctionListing
        # Merchant, status, etc., are set in the view
        exclude = ['merchant', 'current_price', 'status', 'winning_bidder', 'created_at']
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter the 'catch' dropdown to only show available catches
        self.fields['catch'].queryset = Catch.objects.filter(is_available_for_auction=True)

class BidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ['amount']
# auction/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib import messages
from decimal import Decimal
from .models import AuctionListing, AuctionStatus, Bid
from .forms import BidForm
from users.views import is_customer # Import our check function

def homepage_view(request):
    now = timezone.now()
    active_listings = AuctionListing.objects.filter(
        status=AuctionStatus.ACTIVE,
        start_time__lte=now,
        end_time__gt=now
    ).order_by('end_time')
    
    context = {
        'active_listings': active_listings
    }
    return render(request, 'auction/homepage.html', context)

def auction_detail_view(request, pk):
    listing = get_object_or_404(AuctionListing, pk=pk)
    bid_form = BidForm()

    if request.method == 'POST':
        # --- BIDDING LOGIC ---
        if not request.user.is_authenticated or not is_customer(request.user):
            messages.error(request, 'You must be logged in as a Customer to bid.')
            return redirect('login')

        bid_form = BidForm(request.POST)
        if bid_form.is_valid():
            bid_amount = bid_form.cleaned_data['amount']
            
            # --- Validation Checks ---
            if listing.status != AuctionStatus.ACTIVE:
                messages.error(request, 'This auction is not active.')
            elif timezone.now() >= listing.end_time:
                messages.error(request, 'This auction has already ended.')
            elif bid_amount <= listing.current_price:
                messages.error(request, f'Your bid must be higher than the current price of ${listing.current_price}.')
            else:
                # All checks passed! Place the bid.
                new_bid = bid_form.save(commit=False)
                new_bid.bidder = request.user.customer_profile
                new_bid.listing = listing
                new_bid.save()
                
                # Update the auction's current price
                listing.current_price = new_bid.amount
                listing.save()
                
                messages.success(request, f'Bid of ${bid_amount} placed successfully!')
            
            return redirect('auction_detail', pk=listing.pk)

    # --- GET Request Logic ---
    min_bid_amount = listing.current_price + Decimal('0.01')
    context = {
        'listing': listing,
        'bid_form': bid_form,
        'min_bid_amount': min_bid_amount
    }
    return render(request, 'auction/auction_detail.html', context)
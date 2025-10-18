# users/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .forms import (
    UserRegisterForm, 
    FishermanProfileForm, 
    MerchantProfileForm, 
    CustomerProfileForm
)
from django.utils import timezone
from auction.forms import CatchForm, AuctionListingForm
from auction.models import Catch, AuctionListing, AuctionStatus

# --- Registration Views ---

def register_fisherman(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = FishermanProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request, user)
            messages.success(request, 'Fisherman account created successfully!')
            return redirect('homepage')
    else:
        user_form = UserRegisterForm()
        profile_form = FishermanProfileForm()
    
    context = {'user_form': user_form, 'profile_form': profile_form}
    return render(request, 'users/register_fisherman.html', context)

def register_merchant(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = MerchantProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request, user)
            messages.success(request, 'Merchant account created successfully!')
            return redirect('homepage')
    else:
        user_form = UserRegisterForm()
        profile_form = MerchantProfileForm()
    
    context = {'user_form': user_form, 'profile_form': profile_form}
    return render(request, 'users/register_merchant.html', context)

def register_customer(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = CustomerProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request, user)
            messages.success(request, 'Customer account created successfully!')
            return redirect('homepage')
    else:
        user_form = UserRegisterForm()
        profile_form = CustomerProfileForm()
    
    context = {'user_form': user_form, 'profile_form': profile_form}
    return render(request, 'users/register_customer.html', context)


# --- Dashboard Views (with access control) ---

def is_fisherman(user):
    return hasattr(user, 'fisherman_profile')

def is_merchant(user):
    return hasattr(user, 'merchant_profile')

def is_customer(user):
    return hasattr(user, 'customer_profile')


@login_required
@user_passes_test(is_fisherman)
def fisherman_dashboard(request):
    if request.method == 'POST':
        catch_form = CatchForm(request.POST, request.FILES)
        if catch_form.is_valid():
            catch = catch_form.save(commit=False)
            catch.fisherman = request.user.fisherman_profile
            catch.save()
            messages.success(request, 'New catch added to your inventory!')
            return redirect('fisherman_dashboard')
    else:
        catch_form = CatchForm()

    my_catches = Catch.objects.filter(fisherman=request.user.fisherman_profile).order_by('-caught_on')
    context = {
        'catch_form': catch_form,
        'my_catches': my_catches
    }
    return render(request, 'users/dashboard_fisherman.html', context)

@login_required
@user_passes_test(is_merchant)
def merchant_dashboard(request):
    if request.method == 'POST':
        listing_form = AuctionListingForm(request.POST)
        if listing_form.is_valid():
            listing = listing_form.save(commit=False)
            listing.merchant = request.user.merchant_profile

            # --- THIS IS THE FIX ---
            # Always set new auctions to ACTIVE.
            # The homepage view will hide it if the start_time is in the future.
            listing.status = AuctionStatus.ACTIVE
            # --- END OF FIX ---

            listing.save()

            # Mark the catch as no longer available
            catch_to_update = listing.catch
            catch_to_update.is_available_for_auction = False
            catch_to_update.save()

            messages.success(request, 'New auction listing created!')
            return redirect('merchant_dashboard')
    else:
        listing_form = AuctionListingForm()

    my_listings = AuctionListing.objects.filter(merchant=request.user.merchant_profile).order_by('-start_time')
    context = {
        'listing_form': listing_form,
        'my_listings': my_listings
    }
    return render(request, 'users/dashboard_merchant.html', context)


@login_required
@user_passes_test(is_customer)
def customer_dashboard(request):
    my_bids = request.user.customer_profile.bids.all().order_by('-timestamp')
    my_won_auctions = AuctionListing.objects.filter(
        winning_bidder=request.user.customer_profile,
        status=AuctionStatus.SOLD
    )
    
    context = {
        'my_bids': my_bids,
        'my_won_auctions': my_won_auctions
    }
    return render(request, 'users/dashboard_customer.html', context)

@login_required
@user_passes_test(is_merchant)
def delete_auction(request, pk):
    # Find the auction, or return a 404 error if it doesn't exist
    listing = get_object_or_404(AuctionListing, pk=pk)

    # Security check: Make sure this auction belongs to the logged-in merchant
    if listing.merchant != request.user.merchant_profile:
        messages.error(request, "You do not have permission to delete this auction.")
        return redirect('merchant_dashboard')

    # We only allow deleting if the auction hasn't been sold
    if listing.status == AuctionStatus.SOLD:
        messages.error(request, "Cannot delete an auction that has already been sold.")
        return redirect('merchant_dashboard')

    if request.method == 'POST':
        # Get the catch *before* deleting the listing
        catch_to_release = listing.catch

        # Delete the auction
        listing.delete()

        # Reset the catch so it can be used in a new auction
        catch_to_release.is_available_for_auction = True
        catch_to_release.save()

        messages.success(request, f"Auction for '{catch_to_release.fish_type}' has been deleted.")
    else:
        # If someone tries to go to the URL directly (a GET request)
        messages.error(request, "Invalid request method.")

    return redirect('merchant_dashboard')
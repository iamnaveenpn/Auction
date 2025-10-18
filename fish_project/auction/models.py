# auction/models.py

from django.db import models
from django.utils import timezone
from users.models import FishermanProfile, MerchantProfile, CustomerProfile

# 1. Fisherman's Inventory
class Catch(models.Model):
    fisherman = models.ForeignKey(FishermanProfile, on_delete=models.CASCADE, related_name='catches')
    fish_type = models.CharField(max_length=100, help_text="e.g., Tuna, Salmon, Mackerel")
    weight_kg = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200, help_text="e.g., Bay of Bengal")
    caught_on = models.DateTimeField(default=timezone.now)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='catches/', blank=True, null=True)
    is_available_for_auction = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.weight_kg}kg of {self.fish_type} by {self.fisherman.user.username}"

class AuctionStatus(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    ACTIVE = 'ACTIVE', 'Active'
    CLOSED = 'CLOSED', 'Closed' # Auction ended, no winner
    SOLD = 'SOLD', 'Sold'     # Auction ended, has a winner


# 2. The Auction
class AuctionListing(models.Model):
    # The AuctionStatus class is no longer nested inside here

    merchant = models.ForeignKey(MerchantProfile, on_delete=models.CASCADE, related_name='listings')
    catch = models.OneToOneField(Catch, on_delete=models.CASCADE, related_name='auction')
    start_time = models.DateTimeField(help_text="When bidding can begin")
    end_time = models.DateTimeField(help_text="When bidding will end")
    start_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    current_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    
    # This line will now work correctly
    status = models.CharField(max_length=10, choices=AuctionStatus.choices, default=AuctionStatus.PENDING) 
    
    winning_bidder = models.ForeignKey(CustomerProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='won_auctions')
    created_at = models.DateTimeField(auto_now_add=True)
# 3. The Bidding System
class Bid(models.Model):
    listing = models.ForeignKey(AuctionListing, on_delete=models.CASCADE, related_name='bids')
    bidder = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE, related_name='bids')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Ensures bids are ordered from highest to lowest by default
        ordering = ['-amount']

    def __str__(self):
        return f"${self.amount} by {self.bidder.user.username} on {self.listing.id}"
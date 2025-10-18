# payments/models.py

from django.db import models
from auction.models import AuctionListing, CustomerProfile
from users.models import FishermanProfile

class Transaction(models.Model):
    class TransactionStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending Payment'
        PAID = 'PAID', 'Paid'
        FAILED = 'FAILED', 'Failed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    auction = models.OneToOneField(AuctionListing, on_delete=models.PROTECT, related_name='transaction')
    buyer = models.ForeignKey(CustomerProfile, on_delete=models.PROTECT, related_name='transactions')
    
    # The Fisherman (seller) is found via the auction's catch
    seller = models.ForeignKey(FishermanProfile, on_delete=models.PROTECT, related_name='sales')
    
    final_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=TransactionStatus.choices, default=TransactionStatus.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    transaction_id = models.CharField(max_length=100, blank=True, help_text="From payment gateway like Stripe or PayPal")

    def __str__(self):
        return f"Transaction {self.id} for Auction {self.auction.id} - {self.get_status_display()}"
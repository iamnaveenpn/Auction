# auction/tasks.py

from background_task import background
from django.utils import timezone
from .models import AuctionListing, AuctionStatus
from payments.models import Transaction

@background(schedule=60) 
def process_expired_auctions():
    """
    This task now only does one job:
    Find ACTIVE auctions whose end time has passed and close them.
    """
    now = timezone.now()

    # Find auctions that are ACTIVE but their end time has passed.
    listings_to_close = AuctionListing.objects.filter(
        status=AuctionStatus.ACTIVE,
        end_time__lt=now
    )

    print(f'Background Task: Found {listings_to_close.count()} expired auctions to close.')

    for listing in listings_to_close:
        highest_bid = listing.bids.all().order_by('-amount').first()

        if highest_bid:
            # We have a winner
            listing.status = AuctionStatus.SOLD
            listing.winning_bidder = highest_bid.bidder
            listing.current_price = highest_bid.amount
            listing.save()

            # Create transaction only if it doesn't exist
            Transaction.objects.get_or_create(
                auction=listing,
                defaults={
                    'buyer': highest_bid.bidder,
                    'seller': listing.catch.fisherman,
                    'final_amount': highest_bid.amount
                }
            )
            print(f'Background Task: Closed Auction {listing.id} - Winner: {highest_bid.bidder}')

        else:
            # No bids, just close it
            listing.status = AuctionStatus.CLOSED
            listing.save()
            print(f'Background Task: Closed Auction {listing.id} - No bids.')

    # Re-schedule this same task to run again in 1 minute (60 seconds)
    process_expired_auctions(schedule=60)
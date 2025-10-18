# auction/management/commands/close_auctions.py (MODIFIED)

from django.core.management.base import BaseCommand
from auction.tasks import process_expired_auctions # Import our new task

class Command(BaseCommand):
    help = 'Schedules the first background task to close auctions.'

    def handle(self, *args, **options):
        self.stdout.write('Scheduling the auction processing task...')
        process_expired_auctions(schedule=1) # Schedule it to run in 1 second
        self.stdout.write(self.style.SUCCESS('Task scheduled successfully.'))
        self.stdout.write(self.style.WARNING('You must now run "python manage.py process_tasks" to start the worker.'))
from django.core.management.base import BaseCommand
from crm.models import Customer

class Command(BaseCommand):
    help='Delete all soft deleted customers'

    def handler(self, *args, **kwargs):
        deleted,_=Customer.objects.filter(
            is_deleted=True
        ).delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"{deleted} customers removed."
            )
        )
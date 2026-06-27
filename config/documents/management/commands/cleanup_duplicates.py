from django.core.management.base import BaseCommand
from documents.models import Document

class Command(BaseCommand):
    help = "Delete duplicate document records"
    def handle(self, *args, **kwargs):
        duplicates = Document.objects.filter(
            is_duplicate=True
        )
        count = duplicates.count()
        duplicates.delete()
        self.stdout.write(
            self.style.SUCCESS(
                f"{count} duplicate records removed."
            )
        )
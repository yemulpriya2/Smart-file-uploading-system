from django.db.models import Count
from django.db.models import Sum
from .models import Document

class AnalyticsService:
    @staticmethod
    def dashboard_data():
        documents = Document.objects.all()
        return {

            "total_documents": documents.count(),

            "processed_documents": documents.filter(
                status="Processed"
            ).count(),

            "pending_documents": documents.filter(
                status="Pending"
            ).count(),

            "duplicate_documents": documents.filter(
                is_duplicate=True
            ).count(),

            "total_storage_bytes": documents.aggregate(
                total=Sum("file_size")
            )["total"] or 0,

            "file_types": documents.values(
                "extension"
            ).annotate(
                total=Count("id")
            ),
        }
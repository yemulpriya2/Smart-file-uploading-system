from django.contrib import admin
from .models import Document

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "status",
        "extension",
        "file_size",
        "is_duplicate",
        "uploaded_at",
    )

    search_fields = (
        "title",
        "file_hash",
    )

    list_filter = (
        "status",
        "extension",
        "is_duplicate",
    )

    ordering = (
        "-uploaded_at",
    )

    readonly_fields = (
        "file_hash",
        "file_size",
        "mime_type",
        "uploaded_at",
    )

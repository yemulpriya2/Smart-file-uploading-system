import logging

from .models import Document
from .utils import *

logger=logging.getLogger('documents')

class DocumentService:
    @staticmethod
    def process_upload(title,uploaded_file):
        file_hash=generate_sha256(uploaded_file)
        duplicate=Document.objects.filter(file_hash=file_hash).first()

        if duplicate:
            logger.warning(f"Duplicate file upload attempt: {uploaded_file.name}")
            return duplicate

        document=Document.objects.create(
            title=title,
            file=uploaded_file,
            file_hash=file_hash,
            file_size=get_size(uploaded_file),
            extension=get_extension(uploaded_file),
            mime_type=get_mime_type(uploaded_file),
            status='Processed',
            is_duplicate=False

        )
        logger.info(
            f"Document '{document.title}' uploaded successfully."
            )
        return document
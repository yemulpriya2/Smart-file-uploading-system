import logging

from django.db.models.signals import post_save

from django.dispatch import receiver

from .models import Document


logger = logging.getLogger("documents")


@receiver(
        post_save,
        sender=Document
        )

def document_uploaded(
    sender,
    instance,
    created,
    **kwargs
):

    if created:
        logger.info(
            f"New document uploaded: "
            f"{instance.title}"
        )
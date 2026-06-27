import hashlib
import mimetypes
import os
from datetime import datetime


def generate_sha256(file):
    sha=hashlib.sha256()

    for chunk in file.chunks():
        sha.update(chunk)

    file.seek(0)

    return sha.hexdigest()


def get_extension(file):
    return os.path.splitext(file.name)[1].lower()

def get_mime_type(file):
    mime_type, _ = mimetypes.guess_type(file.name)
    return mime_type


def get_size(file):
    return file.size

def upload_path(instance, filename):
    today=datetime.now()
    return (
        f"uploads/"
        f"{today.year}/"
        f"{today.month}/"
        f"{filename}"
    )

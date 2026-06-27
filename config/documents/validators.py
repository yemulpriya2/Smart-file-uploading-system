import os

from django.core.exceptions import ValidationError

MAX_FILE_SIZE = 10 * 1024 * 1024  

ALLOWED_EXTENSIONS = [
    '.pdf',
    '.docx', 
    '.txt',
    '.doc',
    '.docx',
    ]

def validate_file(file):
    if file.size > MAX_FILE_SIZE:
        raise ValidationError(f"File size should not exceed {MAX_FILE_SIZE / (1024 * 1024)} MB.")
    
    extension=os.path.splitext(file.name)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError(f"Invalid file extension. Allowed extensions are: {', '.join(ALLOWED_EXTENSIONS)}.")
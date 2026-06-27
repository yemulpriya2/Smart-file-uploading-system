from django.db import models
from .managers import DocumentManager
from .utils import upload_path
from .storage import upload_document_path

# Create your models here.
class Document(models.Model):
    STATUS=[ 
        ('pending','Pending'),
        ('processed','Processed'),
        ('Processing','Processing'),
        ('Rejected','Rejected'),
    ]

    title=models.CharField(max_length=100)
    file=models.FileField(upload_to=upload_document_path)
    file_hash=models.CharField(max_length=64,unique=True)
    file_size=models.PositiveIntegerField(blank=True, null=True)
    extension=models.CharField(max_length=10)
    status=models.CharField(max_length=10,choices=STATUS,default='pending')
    is_duplicate=models.BooleanField(default=False)
    uploaded_at=models.DateTimeField(auto_now_add=True)
    uploaded_file=models.FileField(upload_to=upload_path, blank=True, null=True)
    mime_type=models.CharField(max_length=50, blank=True, null=True)
    objects=DocumentManager()
    class Meta:
        ordering=['-uploaded_at']


    def __str__(self):
        return self.title

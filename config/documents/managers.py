from django.db import models

class DocumentManager(models.Manager):
    def processed(self):
        return self.filter(status='processed')
    
    def pending(self):
        return self.filter(status='pending')
    
    def duplicate(self):
        return self.filter(is_duplicate=True)
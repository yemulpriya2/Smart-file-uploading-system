from django import forms
from .models import Document
from .validators import validate_file

class DocumentUploadForm(forms.ModelForm):
    class Meta:
        model=Document
        fields=[
            'title',
            'uploaded_file'
        ]

    
    def clean_uploaded_file(self):
        uploaded_file=self.cleaned_data[
            "uploaded_file"
        ]
        validate_file(uploaded_file)

        return uploaded_file
from django.shortcuts import render,redirect
from django.contrib import messages
from .analytics import AnalyticsService
from .forms import *
from .models import *
from .services import *

# Create your views here.
def dashboard(request):
    documents=Document.objects.all()
    context=AnalyticsService.dashboard_data()
    context['documents']=Document.objects.all()

    return render(request,"dashboard.html",context)



def upload_document(request):
    if request.method=="POST":
        form=DocumentUploadForm(
            request.POST,
            request.FILES
        )
        if form.is_valid():
            DocumentService.process_upload(
                title=form.cleaned_data['title'],
                uploaded_file=form.cleaned_data['uploaded_file']
            )
            messages.success(request,"Document uploaded successfully.")
            return redirect('dashboard')
    else:

        form=DocumentUploadForm()
    return render(request,"upload.html",{'form':form})



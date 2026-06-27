from django.urls import path
from .views import *

urlpatterns=[
    path('',dashboard,name='dashboard'),
    path('upload/',upload_document,name='upload_document'),
]
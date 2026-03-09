from django.urls import path

from .views import identify
from contacts import views

urlpatterns = [
    path('identify/', identify, name='identify'),
]
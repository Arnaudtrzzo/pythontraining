from django.urls import path
from .views import ajouter_avis

urlpatterns = [
    path('ajouter/', ajouter_avis, name='ajouter_avis'),
]
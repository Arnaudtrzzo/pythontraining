from django.urls import path
from .views import *

urlpatterns = [
    path('inscription/',aff_inscription,name='aff_inscription'),
    path('inscription',inscrire_membre,name='inscrire_membre'),
    
    
    path('connexion/',aff_connexion,name='aff_connexion'),
    path('connexion',connection_membre,name='connecter'),
    
     path('deconnexion/',deconnexion, name='deconnexion'),
    
   
]

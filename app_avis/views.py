from django.shortcuts import render, redirect
from django.utils import timezone
from django.contrib import messages
from .models import Avis

def ajouter_avis(request):
    if request.method == "POST":
        id_membre = request.session["client"]["id"]
        id_terrain = request.POST.get("id_terrain")
        commentaire = request.POST.get("avis")
        date = timezone.now().strftime('%Y-%m-%d')
        
        if commentaire:
            avis = Avis(
                terrain_id = id_terrain,
                membre_id = id_membre,
                commentaire = commentaire,
                date_creation = str(date)
            )
            avis.save()
            messages.success(request, "Commentaire envoyé avec succès!")
        else:
            messages.error(request, "Le champ commentaire est obligatoire")
            
        return redirect('detail_terrain', x=id_terrain)
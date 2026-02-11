from django.shortcuts import render, redirect
from .models import Ajout_Terrain
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils import timezone
from django.contrib import messages 
from app_reservations.models import Reservation 
from django.http import JsonResponse
from datetime import datetime, date
from app_avis.models import Avis

def aff_terrains(request):
    listes_terrains = Ajout_Terrain.objects.all()
    localisations = set(terrains.localisation for terrains in listes_terrains)
    pagination = Paginator(listes_terrains, 3)
    page_num = request.GET.get('page',1)
    try: 
        page = pagination.page(page_num)
    except:
        page = pagination.page(1)
        
    context = {
        "tous_terrains": listes_terrains,
        "terrain_pagination": page,
        "localisations_unique": localisations
    }
    
    
    return render(request,'index.html',context)


def aff_terrain(request):
    listes_terrains = Ajout_Terrain.objects.all()
    mot_recherche = request.GET.get('valeur_rechercher')
    resultats = []
    
    if mot_recherche:
        resultats = Ajout_Terrain.objects.filter(Q(localisation__icontains=mot_recherche))
        
    return render(request,"tout_terrains.html",{"terrains_tout":listes_terrains,"resultats":resultats,"mot_rech":mot_recherche})

def get_terrain_availability(request, terrain_id):
    try:
        date_selected = request.GET.get('date')
        if date_selected:
            date_obj = datetime.strptime(date_selected, '%Y-%m-%d').date()
        else:
            date_obj = date.today()

        creneaux = Reservation.get_creneaux_disponibles(terrain_id, date_obj)
        has_available_slots = any(c['disponible'] for c in creneaux)

        return JsonResponse({
            'creneaux': creneaux,
            'has_available_slots': has_available_slots
        })
    except Exception as e:
        return JsonResponse({
            'error': str(e)
        }, status=400)

def detail_terrain(request, x):
    terrain = Ajout_Terrain.objects.get(pk=x)
    today = date.today()
    creneaux = Reservation.get_creneaux_disponibles(terrain.id, today)
    
    # maka anze  avis
    avis_list = Avis.objects.filter(terrain=terrain)\
                          .select_related('membre')\
                          .order_by('-date_creation')\
                          .values_list(
                              'id', 
                              'date_creation',
                              'commentaire',
                              'membre__nom',
                              'membre__email',
                             
                          )
    
    context = {
        'terrain': terrain,
        'today': today,
        'creneaux': creneaux,
        'has_available_slots': any(c['disponible'] for c in creneaux),
        'avis': avis_list,
        'nbr_avis': len(avis_list)
    }
    return render(request, 'details.html', context)


def reserver_terrain(request, terrain_id):
    if request.method == 'POST':
        try:
            heure_debut = datetime.strptime(request.POST.get('heure_debut'), '%H:%M').time()
            date_reservation = datetime.strptime(request.POST.get('date'), '%Y-%m-%d').date()
            
            # Vérifier si le créneau n'est pas dans le passé
            now = timezone.localtime() 
            if date_reservation == now.date() and heure_debut <= now.time():
                messages.error(request, "Impossible de réserver un créneau passé")
                return redirect('detail_terrain', x=terrain_id)

            if request.session.get('client'):
                terrain = Ajout_Terrain.objects.get(pk=terrain_id)
                # Ajoutez ici votre logique de réservation
                messages.success(request, "Demande de réservation envoyée avec succès!")
                return redirect('detail_terrain', x=terrain_id)
            else:
                messages.error(request, "Vous devez être connecté pour réserver un terrain")
                return redirect('aff_connexion')

        except Exception as e:
            messages.error(request, "Une erreur est survenue lors de la réservation")
            return redirect('detail_terrain', x=terrain_id)
    
    return redirect('detail_terrain', x=terrain_id)
    
def index(request):
    terrain_pagination = Ajout_Terrain.objects.all()[:3]
    return render(request, "index.html", {"terrain_pagination": terrain_pagination})
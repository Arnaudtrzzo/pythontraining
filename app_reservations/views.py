from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
import stripe
from .models import Reservation
from app_terrains.models import Ajout_Terrain
from django.core.mail import send_mail
from django.template.loader import render_to_string
#from django.utils.html import strip_tags
from datetime import datetime, date
from django.http import HttpResponse
from xhtml2pdf import pisa
from io import BytesIO
from django.contrib.auth.decorators import login_required
from django.template.loader import get_template


stripe.api_key = settings.STRIPE_SECRET_KEY

def reservation_terrain(request, terrain_id):
    if not request.session.get('client'):
        messages.error(request, "Veuillez vous connecter pour réserver")
        return redirect('aff_connexion')

    try:
        terrain = Ajout_Terrain.objects.get(pk=terrain_id)
        
        # alaina date sélectionnée ou utiliser androany
        date_selected = request.GET.get('date')
        if date_selected:
            date_selected = datetime.strptime(date_selected, '%Y-%m-%d').date()
        else:
            date_selected = date.today()

        if request.method == 'POST':
            try:
                # ilay créneau 
                heure_debut = request.POST.get('heure_debut')
                heure_fin = request.POST.get('heure_fin')
                date_reservation = request.POST.get('date')

                if Reservation.objects.filter(
                    terrain=terrain,
                    date_reservation=date_reservation,
                    heure_debut=heure_debut,
                    heure_fin=heure_fin,
                    statut='confirme'
                ).exists():
                    messages.error(request, "Ce créneau est déjà réservé")
                    return redirect('reserver', terrain_id=terrain_id)

                # Créer la session Stripe
                prix = 2000  # 20€ en centimes
                session = stripe.checkout.Session.create(
                    payment_method_types=['card'],
                    line_items=[{
                        'price_data': {
                            'currency': 'eur',
                            'product_data': {
                                'name': f'Réservation {terrain.terrain}',
                                'description': f'Date: {date_reservation}, de {heure_debut} à {heure_fin}',
                            },
                            'unit_amount': prix,
                        },
                        'quantity': 1,
                    }],
                    mode='payment',
                    success_url=request.build_absolute_uri(f'/reservation/success/{terrain_id}/'),
                    cancel_url=request.build_absolute_uri(f'/reservation/cancel/{terrain_id}/')
                )

                # Créer la réservation en attente
                reservation = Reservation.objects.create(
                    terrain=terrain,
                    membre_id=request.session['client']['id'],
                    date_reservation=date_reservation,
                    heure_debut=heure_debut,
                    heure_fin=heure_fin,
                    prix=prix/100,
                    stripe_payment_id=session.id
                )

                return redirect(session.url)

            except Exception as e:
                print(f"Erreur : {e}")
                messages.error(request, "Une erreur est survenue lors de la réservation")
                return redirect('reserver', terrain_id=terrain_id)

        # Récupérer les créneaux pour la date sélectionnée
        creneaux = Reservation.get_creneaux_disponibles(terrain_id, date_selected)
        
        context = {
            'terrain': terrain,
            'creneaux': creneaux,
            'today': date.today(),
            'date_selected': date_selected,
        }
        
        return render(request, 'reservation.html', context)

    except Exception as e:
        print(f"Erreur: {e}")  # Debug
        messages.error(request, "Une erreur est survenue")
        return redirect('accueil')
    
    

def reservation_success(request, terrain_id):
    try:
        terrain = Ajout_Terrain.objects.get(pk=terrain_id)
        client = request.session.get('client', {})
        
        # Mettre à jour le statut de la réservation
        reservation = Reservation.objects.filter(
            terrain_id=terrain_id,
            membre_id=client['id']
        ).latest('date_creation')
        reservation.statut = 'confirme'
        reservation.save()
        
        # Mettre à jour le statut du terrain
        terrain.statut = 'reserve'
        terrain.save()
        
        messages.success(request, "Paiement confirmé ! Le terrain est maintenant réservé.")
        
    except Exception as e:
        print(f"Erreur : {e}")
        messages.error(request, "Une erreur est survenue lors de la réservation.")
    
    return redirect('detail_terrain', x=terrain_id)

def reservation_cancel(request, terrain_id):
    messages.warning(request, "La réservation a été annulée")
    return redirect('detail_terrain', x=terrain_id)


@login_required
def generer_facture(request, reservation_id):
    try:
        reservation = Reservation.objects.select_related('membre', 'terrain').get(id=reservation_id)
        
        # Vérifier que l'utilisateur est bien le propriétaire de la réservation
        if request.session['client']['id'] != reservation.membre.id:
            return HttpResponse("Non autorisé", status=403)
        
        # Charger le template
        template = get_template('facture.html')
        context = {'reservation': reservation}
        html = template.render(context)
        
        # Créer le PDF
        result = BytesIO()
        pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)
        
        if not pdf.err:
            response = HttpResponse(result.getvalue(), content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="facture_{reservation_id}.pdf"'
            return response
        
        return HttpResponse("Erreur lors de la génération du PDF", status=500)
        
    except Reservation.DoesNotExist:
        return HttpResponse("Réservation non trouvée", status=404)

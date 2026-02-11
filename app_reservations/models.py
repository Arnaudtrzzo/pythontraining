from django.db import models
from app_terrains.models import Ajout_Terrain
from app_membres.models import Membres
from django.utils import timezone
from datetime import datetime, time, timedelta

class Reservation(models.Model):
    terrain = models.ForeignKey(Ajout_Terrain, on_delete=models.CASCADE)
    membre = models.ForeignKey(Membres, on_delete=models.CASCADE)
    date_reservation = models.DateField()
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    stripe_payment_id = models.CharField(max_length=100, blank=True)
    statut = models.CharField(max_length=20, default='en_attente')
    date_creation = models.DateTimeField(auto_now_add=True)



    @staticmethod
    def get_creneaux_disponibles(terrain_id, date_selected):
        now = timezone.localtime()
        current_time = now.time()
        today = now.date()

        creneaux_fixes = [
            {'debut': time(8, 0), 'fin': time(10, 0)},
            {'debut': time(10, 0), 'fin': time(12, 0)},
            {'debut': time(12, 0), 'fin': time(14, 0)},
            {'debut': time(14, 0), 'fin': time(16, 0)},
            {'debut': time(16, 0), 'fin': time(18, 0)},
            {'debut': time(18, 0), 'fin': time(20, 0)},
            {'debut': time(20, 0), 'fin': time(22, 0)},
        ]

        # Récupérer les réservations existantes
        reservations_existantes = Reservation.objects.filter(
            terrain_id=terrain_id,
            date_reservation=date_selected,
            statut='confirme'
        ).values_list('heure_debut', 'heure_fin')

        creneaux = []
        for creneau in creneaux_fixes:
            disponible = True
            est_passe = False
            
            # Vérifier si le créneau est dans le passé
            if date_selected == today and creneau['debut'] <= current_time:
                est_passe = True
                disponible = False
            
            # Vérifier si le créneau est réservé
            for res_debut, res_fin in reservations_existantes:
                if creneau['debut'] == res_debut and creneau['fin'] == res_fin:
                    disponible = False
                    break

            creneaux.append({
                'debut': creneau['debut'].strftime('%H:%M'),
                'fin': creneau['fin'].strftime('%H:%M'),
                'disponible': disponible,
                'est_passe': est_passe
            })

        return creneaux

    def __str__(self):
        return f"Réservation de {self.membre.nom} - {self.terrain.terrain}"
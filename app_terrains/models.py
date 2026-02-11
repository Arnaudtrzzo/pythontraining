from django.db import models


class Ajout_Terrain(models.Model):
    STATUT_CHOICES = [
        ("disponible", "Disponible"),
        ("reserve", "Réservé"),
    ]
    terrain = models.CharField(max_length=100)
    localisation = models.TextField()
    statut = models.CharField(max_length=50)
    images = models.ImageField(upload_to="images/")
    statut = models.CharField(
        max_length=20, choices=STATUT_CHOICES, default="disponible"
    )

    latitude = models.DecimalField(
        max_digits=9, decimal_places=6, null=True, blank=True
    )
    longitude = models.DecimalField(
        max_digits=9, decimal_places=6, null=True, blank=True
    )

    def __str__(self):
        return self.terrain

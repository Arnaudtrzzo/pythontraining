from django.db import models
from app_terrains.models import Ajout_Terrain
from app_membres.models import Membres

class Avis(models.Model):
    terrain = models.ForeignKey(Ajout_Terrain, on_delete=models.CASCADE)
    membre = models.ForeignKey(Membres, on_delete=models.CASCADE)
    commentaire = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Avis"
        verbose_name_plural = "Avis"

    def __str__(self):
        return f"Avis de {self.membre.nom} sur {self.terrain.terrain}"
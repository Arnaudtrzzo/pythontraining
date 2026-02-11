from django.contrib import admin
from .models import Ajout_Terrain
# Register your models here.

class AdminTerrain(admin.ModelAdmin):
    list_display = ('terrain','localisation','statut')
admin.site.register(Ajout_Terrain,AdminTerrain)

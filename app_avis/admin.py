from django.contrib import admin
from .models import Avis

@admin.register(Avis)
class AvisAdmin(admin.ModelAdmin):
    list_display = ('membre', 'terrain', 'date_creation')
    list_filter = ('terrain', 'date_creation')
    search_fields = ('membre__nom', 'terrain__terrain', 'commentaire')
    date_hierarchy = 'date_creation'
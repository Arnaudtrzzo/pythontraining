from django.contrib import admin
from .models import Membres
# Register your models here.
class AdminMembres(admin.ModelAdmin):
    list_display = ("nom","date_naissance","email","images")
    
    # def has_add_permission(self, request,obj = ...):
    #     pass
    def has_change_permission(self, request, obj = ...):
        pass
    
    
admin.site.register(Membres,AdminMembres)
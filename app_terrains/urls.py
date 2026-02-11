from django.urls import path
from .views import *

urlpatterns = [
    path('',aff_terrains,name='aff_terrains'),
    path('terrain/',aff_terrain,name='aff_terrain'),
    path('detail/<int:x>', detail_terrain, name="detail_terrain"),
    path('reserver/<int:id>/',reserver_terrain, name='reserver'),
    path('api/availability/<int:terrain_id>/',get_terrain_availability, name='terrain_availability'),
]

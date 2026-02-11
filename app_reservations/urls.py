from django.urls import path
from . import views

urlpatterns = [
    path('reserver/<int:terrain_id>/', views.reservation_terrain, name='reserver'),
    path('success/<int:terrain_id>/', views.reservation_success, name='reservation_success'),
    path('cancel/<int:terrain_id>/', views.reservation_cancel, name='reservation_cancel'),
    
]
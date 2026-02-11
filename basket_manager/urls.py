from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from app_terrains.views import index
from django.conf.urls import handler404
from django.shortcuts import redirect
from django.conf.urls import handler500

def handler404(request, exception):
    return redirect('iindex')  # 'accueil' est le name de votre URL principale
def handler500(request):
    return redirect('index')


urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', include('app_terrains.urls')),
    
    path('', include('app_membres.urls')),
    
    path('avis/', include('app_avis.urls')),
    
    path('terrain/', include('app_terrains.urls')),
    
    path('reservation/', include('app_reservations.urls')),
    
    path('', index, name='index'),
]

# Servir les fichiers media en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = handler404
handler500 = handler500

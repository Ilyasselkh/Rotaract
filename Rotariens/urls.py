from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('membres/', views.membres, name='membres'),
    path('membres/<int:membre_id>/', views.detail_membre, name='detail_membre'),
    path('evenements/<int:evenement_id>/', views.detail_evenement, name='detail_evenement'),
    path('devenir-membre/', views.devenir_membre, name='devenir_membre'),
    path('notre-equipe/', views.equipe, name='equipe'),
    path('presentation/', views.presentation, name='presentation'),
    path('success/', views.success_view, name='success'),  # Page de succès
    path('evenements/', views.evenements, name='evenements'),
    path('liste_evenements/', views.liste_evenements, name='liste_evenements'),
    path('NosClubs/', views.NosClubs, name='NosClubs'),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    

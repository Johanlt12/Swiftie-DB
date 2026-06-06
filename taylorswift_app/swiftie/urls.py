from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Eras
    path('eras/', views.era_lista, name='era_lista'),
    path('eras/nueva/', views.era_crear, name='era_crear'),
    path('eras/<int:pk>/', views.era_detalle, name='era_detalle'),
    path('eras/<int:pk>/editar/', views.era_editar, name='era_editar'),
    path('eras/<int:pk>/eliminar/', views.era_eliminar, name='era_eliminar'),

    # Álbumes
    path('albumes/', views.album_lista, name='album_lista'),
    path('albumes/nuevo/', views.album_crear, name='album_crear'),
    path('albumes/<int:pk>/', views.album_detalle, name='album_detalle'),
    path('albumes/<int:pk>/editar/', views.album_editar, name='album_editar'),
    path('albumes/<int:pk>/eliminar/', views.album_eliminar, name='album_eliminar'),

    # Canciones
    path('canciones/', views.cancion_lista, name='cancion_lista'),
    path('canciones/nueva/', views.cancion_crear, name='cancion_crear'),
    path('canciones/<int:pk>/editar/', views.cancion_editar, name='cancion_editar'),
    path('canciones/<int:pk>/eliminar/', views.cancion_eliminar, name='cancion_eliminar'),

    # Conciertos
    path('conciertos/', views.concierto_lista, name='concierto_lista'),
    path('conciertos/nuevo/', views.concierto_crear, name='concierto_crear'),
    path('conciertos/<int:pk>/editar/', views.concierto_editar, name='concierto_editar'),
    path('conciertos/<int:pk>/eliminar/', views.concierto_eliminar, name='concierto_eliminar'),
]

from django.contrib import admin
from .models import Era, Album, Cancion, Concierto


@admin.register(Era)
class EraAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'anio_inicio', 'anio_fin', 'color_representativo']
    search_fields = ['nombre']


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'era', 'anio_lanzamiento', 'es_taylors_version']
    list_filter = ['era', 'es_taylors_version']
    search_fields = ['titulo']


@admin.register(Cancion)
class CancionAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'album', 'numero_pista', 'duracion_segundos', 'es_vault_track']
    list_filter = ['album', 'es_vault_track']
    search_fields = ['titulo']


@admin.register(Concierto)
class ConciertoAdmin(admin.ModelAdmin):
    list_display = ['gira', 'ciudad', 'pais', 'fecha', 'estadio', 'asistentes']
    list_filter = ['gira', 'pais']
    search_fields = ['ciudad', 'estadio']

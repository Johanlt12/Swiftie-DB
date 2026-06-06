from django import forms
from .models import Era, Album, Cancion, Concierto


class EraForm(forms.ModelForm):
    class Meta:
        model = Era
        fields = ['nombre', 'anio_inicio', 'anio_fin', 'color_representativo', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ej: Fearless Era'}),
            'anio_inicio': forms.NumberInput(attrs={'class': 'form-control'}),
            'anio_fin': forms.NumberInput(attrs={'class': 'form-control'}),
            'color_representativo': forms.TextInput(attrs={'class': 'form-control', 'type': 'color'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class AlbumForm(forms.ModelForm):
    class Meta:
        model = Album
        fields = ['era', 'titulo', 'anio_lanzamiento', 'es_taylors_version', 'descripcion']
        widgets = {
            'era': forms.Select(attrs={'class': 'form-control'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ej: Fearless'}),
            'anio_lanzamiento': forms.NumberInput(attrs={'class': 'form-control'}),
            'es_taylors_version': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class CancionForm(forms.ModelForm):
    class Meta:
        model = Cancion
        fields = ['album', 'titulo', 'numero_pista', 'duracion_segundos', 'es_vault_track', 'letra_fragmento']
        widgets = {
            'album': forms.Select(attrs={'class': 'form-control'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ej: Love Story'}),
            'numero_pista': forms.NumberInput(attrs={'class': 'form-control'}),
            'duracion_segundos': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'ej: 235'}),
            'es_vault_track': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'letra_fragmento': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class ConciertoForm(forms.ModelForm):
    class Meta:
        model = Concierto
        fields = ['era', 'gira', 'ciudad', 'pais', 'fecha', 'estadio', 'asistentes', 'notas']
        widgets = {
            'era': forms.Select(attrs={'class': 'form-control'}),
            'gira': forms.Select(attrs={'class': 'form-control'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control'}),
            'pais': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'estadio': forms.TextInput(attrs={'class': 'form-control'}),
            'asistentes': forms.NumberInput(attrs={'class': 'form-control'}),
            'notas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

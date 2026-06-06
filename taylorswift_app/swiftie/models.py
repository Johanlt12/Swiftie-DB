from django.db import models


class Era(models.Model):
    """Una 'era' de Taylor Swift (p.ej. Fearless Era, Reputation Era)"""
    nombre = models.CharField(max_length=100)
    anio_inicio = models.IntegerField(verbose_name='Año de inicio')
    anio_fin = models.IntegerField(null=True, blank=True, verbose_name='Año de fin')
    color_representativo = models.CharField(max_length=7, default='#9B59B6', help_text='Código hex, ej: #9B59B6')
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Era'
        verbose_name_plural = 'Eras'
        ordering = ['anio_inicio']

    def __str__(self):
        return self.nombre


class Album(models.Model):
    """Álbum de Taylor Swift"""
    era = models.ForeignKey(Era, on_delete=models.CASCADE, related_name='albumes')
    titulo = models.CharField(max_length=200)
    anio_lanzamiento = models.IntegerField()
    es_taylors_version = models.BooleanField(default=False, verbose_name="¿Es Taylor's Version?")
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Álbum'
        verbose_name_plural = 'Álbumes'
        ordering = ['anio_lanzamiento']

    def __str__(self):
        tv = " (Taylor's Version)" if self.es_taylors_version else ""
        return f"{self.titulo}{tv}"


class Cancion(models.Model):
    """Canción de un álbum"""
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='canciones')
    titulo = models.CharField(max_length=200)
    numero_pista = models.IntegerField()
    duracion_segundos = models.IntegerField(help_text='Duración en segundos')
    es_vault_track = models.BooleanField(default=False, verbose_name='¿Es Vault Track?')
    letra_fragmento = models.TextField(blank=True, verbose_name='Fragmento de letra')

    class Meta:
        verbose_name = 'Canción'
        verbose_name_plural = 'Canciones'
        ordering = ['album', 'numero_pista']

    def duracion_formateada(self):
        minutos = self.duracion_segundos // 60
        segundos = self.duracion_segundos % 60
        return f"{minutos}:{segundos:02d}"

    def __str__(self):
        return f"{self.numero_pista}. {self.titulo} ({self.album})"


class Concierto(models.Model):
    """Concierto o show de una gira"""
    GIRAS = [
        ('fearless', 'Fearless Tour'),
        ('speak_now', 'Speak Now World Tour'),
        ('red', 'Red Tour'),
        ('1989', '1989 World Tour'),
        ('reputation', 'reputation Stadium Tour'),
        ('lover', 'Lover Fest (cancelado)'),
        ('eras', 'The Eras Tour'),
    ]
    era = models.ForeignKey(Era, on_delete=models.SET_NULL, null=True, related_name='conciertos')
    gira = models.CharField(max_length=50, choices=GIRAS)
    ciudad = models.CharField(max_length=100)
    pais = models.CharField(max_length=100)
    fecha = models.DateField()
    estadio = models.CharField(max_length=200)
    asistentes = models.IntegerField(null=True, blank=True)
    notas = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Concierto'
        verbose_name_plural = 'Conciertos'
        ordering = ['fecha']

    def __str__(self):
        return f"{self.get_gira_display()} – {self.ciudad}, {self.pais} ({self.fecha})"
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Era, Album, Cancion, Concierto
from .forms import EraForm, AlbumForm, CancionForm, ConciertoForm


# ───────────── HOME ─────────────

def home(request):
    from django.urls import reverse

    # Uso de while: contar eras activas (sin año de fin)
    eras_activas = 0
    eras_list = list(Era.objects.all())
    i = 0
    while i < len(eras_list):
        if eras_list[i].anio_fin is None:
            eras_activas += 1
        i += 1

    stats = [
        ('🌙', 'Eras', Era.objects.count(), reverse('era_lista')),
        ('💿', 'Álbumes', Album.objects.count(), reverse('album_lista')),
        ('🎵', 'Canciones', Cancion.objects.count(), reverse('cancion_lista')),
        ('🎤', 'Conciertos', Concierto.objects.count(), reverse('concierto_lista')),
    ]
    contexto = {
        'stats': stats,
        'eras_recientes': Era.objects.order_by('-anio_inicio')[:3],
        'eras_activas': eras_activas,
    }
    return render(request, 'swiftie/home.html', contexto)


# ───────────── ERAS ─────────────

def era_lista(request):
    eras = Era.objects.all()
    return render(request, 'swiftie/era_lista.html', {'eras': eras})


def era_detalle(request, pk):
    era = get_object_or_404(Era, pk=pk)
    return render(request, 'swiftie/era_detalle.html', {'era': era})


def era_crear(request):
    if request.method == 'POST':
        form = EraForm(request.POST)
        if form.is_valid():
            era = form.save()
            messages.success(request, f'Era "{era.nombre}" creada exitosamente ✨')
            return redirect('era_lista')
    else:
        form = EraForm()
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': 'Nueva Era', 'icono': '🌟'})


def era_editar(request, pk):
    era = get_object_or_404(Era, pk=pk)
    if request.method == 'POST':
        form = EraForm(request.POST, instance=era)
        if form.is_valid():
            form.save()
            messages.success(request, f'Era "{era.nombre}" actualizada 🎉')
            return redirect('era_lista')
    else:
        form = EraForm(instance=era)
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': f'Editar: {era.nombre}', 'icono': '✏️'})


def era_eliminar(request, pk):
    era = get_object_or_404(Era, pk=pk)
    if request.method == 'POST':
        nombre = era.nombre
        era.delete()
        messages.warning(request, f'Era "{nombre}" eliminada.')
        return redirect('era_lista')
    return render(request, 'swiftie/confirmar_eliminar.html', {'objeto': era, 'tipo': 'Era'})


# ───────────── ÁLBUMES ─────────────

def album_lista(request):
    albumes = Album.objects.select_related('era').all()
    return render(request, 'swiftie/album_lista.html', {'albumes': albumes})


def album_detalle(request, pk):
    album = get_object_or_404(Album, pk=pk)
    canciones = album.canciones.all()
    return render(request, 'swiftie/album_detalle.html', {'album': album, 'canciones': canciones})


def album_crear(request):
    if request.method == 'POST':
        form = AlbumForm(request.POST)
        if form.is_valid():
            album = form.save()
            messages.success(request, f'Álbum "{album.titulo}" creado ✨')
            return redirect('album_lista')
    else:
        form = AlbumForm()
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': 'Nuevo Álbum', 'icono': '💿'})


def album_editar(request, pk):
    album = get_object_or_404(Album, pk=pk)
    if request.method == 'POST':
        form = AlbumForm(request.POST, instance=album)
        if form.is_valid():
            form.save()
            messages.success(request, f'Álbum "{album.titulo}" actualizado 🎉')
            return redirect('album_lista')
    else:
        form = AlbumForm(instance=album)
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': f'Editar: {album.titulo}', 'icono': '✏️'})


def album_eliminar(request, pk):
    album = get_object_or_404(Album, pk=pk)
    if request.method == 'POST':
        titulo = album.titulo
        album.delete()
        messages.warning(request, f'Álbum "{titulo}" eliminado.')
        return redirect('album_lista')
    return render(request, 'swiftie/confirmar_eliminar.html', {'objeto': album, 'tipo': 'Álbum'})


# ───────────── CANCIONES ─────────────

def cancion_lista(request):
    canciones = Cancion.objects.select_related('album__era').all()
    return render(request, 'swiftie/cancion_lista.html', {'canciones': canciones})


def cancion_crear(request):
    if request.method == 'POST':
        form = CancionForm(request.POST)
        if form.is_valid():
            cancion = form.save()
            messages.success(request, f'Canción "{cancion.titulo}" creada ✨')
            return redirect('cancion_lista')
    else:
        form = CancionForm()
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': 'Nueva Canción', 'icono': '🎵'})


def cancion_editar(request, pk):
    cancion = get_object_or_404(Cancion, pk=pk)
    if request.method == 'POST':
        form = CancionForm(request.POST, instance=cancion)
        if form.is_valid():
            form.save()
            messages.success(request, f'Canción "{cancion.titulo}" actualizada 🎉')
            return redirect('cancion_lista')
    else:
        form = CancionForm(instance=cancion)
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': f'Editar: {cancion.titulo}', 'icono': '✏️'})


def cancion_eliminar(request, pk):
    cancion = get_object_or_404(Cancion, pk=pk)
    if request.method == 'POST':
        titulo = cancion.titulo
        cancion.delete()
        messages.warning(request, f'Canción "{titulo}" eliminada.')
        return redirect('cancion_lista')
    return render(request, 'swiftie/confirmar_eliminar.html', {'objeto': cancion, 'tipo': 'Canción'})


# ───────────── CONCIERTOS ─────────────

def concierto_lista(request):
    conciertos = Concierto.objects.select_related('era').all()
    return render(request, 'swiftie/concierto_lista.html', {'conciertos': conciertos})


def concierto_crear(request):
    if request.method == 'POST':
        form = ConciertoForm(request.POST)
        if form.is_valid():
            concierto = form.save()
            messages.success(request, f'Concierto en "{concierto.ciudad}" creado ✨')
            return redirect('concierto_lista')
    else:
        form = ConciertoForm()
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': 'Nuevo Concierto', 'icono': '🎤'})


def concierto_editar(request, pk):
    concierto = get_object_or_404(Concierto, pk=pk)
    if request.method == 'POST':
        form = ConciertoForm(request.POST, instance=concierto)
        if form.is_valid():
            form.save()
            messages.success(request, f'Concierto actualizado 🎉')
            return redirect('concierto_lista')
    else:
        form = ConciertoForm(instance=concierto)
    return render(request, 'swiftie/formulario.html', {'form': form, 'titulo': 'Editar Concierto', 'icono': '✏️'})


def concierto_eliminar(request, pk):
    concierto = get_object_or_404(Concierto, pk=pk)
    if request.method == 'POST':
        concierto.delete()
        messages.warning(request, 'Concierto eliminado.')
        return redirect('concierto_lista')
    return render(request, 'swiftie/confirmar_eliminar.html', {'objeto': concierto, 'tipo': 'Concierto'})
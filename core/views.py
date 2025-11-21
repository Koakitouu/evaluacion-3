from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from datetime import timedelta
from .models import Sala, Reserva
from .forms import ReservaForm

# Create your views here.

def home(request):
    salas_ocupadas = Sala.objects.filter(disponible=False)
    
    for sala in salas_ocupadas:
        ultima_reserva = sala.reservas.last()
        if ultima_reserva and ultima_reserva.hora_termino < timezone.now():
            sala.disponible = True
            sala.save()

    lista_salas = Sala.objects.all().order_by('nombre')
    return render(request, 'home.html', {'salas': lista_salas})

def reservar_sala(request, sala_id):
    sala_obj = get_object_or_404(Sala, pk=sala_id)
    
    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid() and sala_obj.disponible:
            nue_reserva = form.save(commit=False)
            nue_reserva.sala = sala_obj
            nue_reserva.hora_termino = timezone.now() + timedelta(hours=2)
            nue_reserva.save()
            
            sala_obj.disponible = False
            sala_obj.save()
            
            return redirect('home')
    else:
        form = ReservaForm()

    return render(request, 'reservar.html', {'sala': sala_obj, 'form': form})
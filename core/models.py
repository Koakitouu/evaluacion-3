from django.db import models

# Create your models here.

class Sala(models.Model):
    nombre = models.CharField(max_length=50)
    capacidad = models.PositiveIntegerField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} - Cap: {self.capacidad}"

class Reserva(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE, related_name='reservas')
    rut_alumno = models.CharField(max_length=12)
    creado_en = models.DateTimeField(auto_now_add=True)
    hora_termino = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Reserva: {self.rut_alumno}"
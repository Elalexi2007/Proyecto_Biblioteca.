from django.db import models
from django.contrib.auth.models import User
from libros.models import Libro


class Reserva(models.Model):

    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('Aprobada', 'Aprobada'),
        ('Devuelto', 'Devuelto'),
        ('Cancelada', 'Cancelada'),
    ]

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reservas'
    )

    libro = models.ForeignKey(
        Libro,
        on_delete=models.CASCADE,
        related_name='reservas'
    )

    fecha_reserva = models.DateTimeField(auto_now_add=True)

    fecha_devolucion = models.DateField(
        null=True,
        blank=True
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='Pendiente'
    )

    def __str__(self):
        return f"{self.usuario.username} - {self.libro.titulo}"
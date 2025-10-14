from django.db import models

class Usuario(models.Model):
    # Definimos las opciones para el campo 'rol'
    ROLES= [
        ('pasajero', 'Pasajero'),
        ('conductor', 'Conductor'),
    ]

    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    rol = models.CharField(max_length=10, choices=ROLES, default='pasajero')
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.rol.capitalize()}: {self.nombre} ({self.email})'
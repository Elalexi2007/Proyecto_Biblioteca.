from django.db import models

class Libro(models.Model):

    CATEGORIAS = [
        ('Novela', 'Novela'),
        ('Historia', 'Historia'),
        ('Ciencia', 'Ciencia'),
        ('Tecnología', 'Tecnología'),
        ('Programación', 'Programación'),
        ('Infantil', 'Infantil'),
        ('Otro', 'Otro'),
    ]

    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100)
    editorial = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50, choices=CATEGORIAS)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='libros/')
    cantidad = models.PositiveIntegerField(default=1)
    disponibles = models.PositiveIntegerField(default=1)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
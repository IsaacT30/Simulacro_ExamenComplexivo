from django.db import models

class categoria (models.Model):
    nombre = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.nombre

class Pelicula(models.Model):
    categoria = models.ForeignKey(categoria, on_delete=models.PROTECT, related_name="Peliculas")
    tipo = models.CharField(max_length=120)
    anio = models.IntegerField()
    nombre = models.CharField(max_length=20, unique=True)
    color = models.CharField(max_length=60, blank=True, default="")
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.categoria.nombre} {self.tipo} ({self.nombre})"
    
    #marca = categoria
    #vehiculo = pelicula
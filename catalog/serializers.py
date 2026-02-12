from rest_framework import serializers
from .models import categoria, Pelicula

class categoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = categoria
        fields = ["id", "nombre"]

class PeliculaSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source="categoria.nombre", read_only=True)

    class Meta:
        model = Pelicula
        fields = ["id", "categoria", "categoria_nombre", "modelo", "anio", "placa", "color", "creado_en"]
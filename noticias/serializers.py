# noticias/serializers.py
from rest_framework import serializers
from .models import Categoria, Autor, Noticia

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'


class NoticiaSerializer(serializers.ModelSerializer):
    # Campos de solo lectura para mostrar el nombre además del ID en las consultas GET
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')
    autor_nombre = serializers.ReadOnlyField(source='autor.nombre')

    class Meta:
        model = Noticia
        fields = '__all__'
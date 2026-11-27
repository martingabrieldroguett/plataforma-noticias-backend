from django import forms

from .models import Autor, Categoria, Noticia


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion"]
        labels = {"descripcion": "Descripción"}
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "control", "placeholder": "Ej. Cultura"}),
            "descripcion": forms.Textarea(attrs={"class": "control", "rows": 3}),
        }


class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ["nombre", "email", "biografia"]
        labels = {"email": "Correo electrónico", "biografia": "Biografía"}
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "control", "placeholder": "Nombre del autor"}),
            "email": forms.EmailInput(attrs={"class": "control", "placeholder": "autor@ejemplo.cl"}),
            "biografia": forms.Textarea(attrs={"class": "control", "rows": 4}),
        }


class NoticiaForm(forms.ModelForm):
    class Meta:
        model = Noticia
        fields = ["titulo", "contenido", "autor", "categoria", "estado"]
        labels = {"titulo": "Título", "categoria": "Categoría"}
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "control", "placeholder": "Titular de la noticia"}),
            "contenido": forms.Textarea(attrs={"class": "control", "rows": 8}),
            "autor": forms.Select(attrs={"class": "control"}),
            "categoria": forms.Select(attrs={"class": "control"}),
            "estado": forms.Select(attrs={"class": "control"}),
        }

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from rest_framework.permissions import DjangoModelPermissions
from rest_framework.viewsets import ModelViewSet

from .forms import AutorForm, CategoriaForm, NoticiaForm
from .models import Autor, Categoria, Noticia
from .serializers import AutorSerializer, CategoriaSerializer, NoticiaSerializer

def bienvenida(request):
    return render(request, 'bienvenida.html')

def pagina_error(request, exception=None):
    return render(request, 'error.html', status=404)


class CategoriaViewSet(ModelViewSet):
    queryset = Categoria.objects.order_by("nombre")
    serializer_class = CategoriaSerializer
    permission_classes = [DjangoModelPermissions]


class AutorViewSet(ModelViewSet):
    queryset = Autor.objects.order_by("nombre", "pk")
    serializer_class = AutorSerializer
    permission_classes = [DjangoModelPermissions]


class NoticiaViewSet(ModelViewSet):
    queryset = Noticia.objects.select_related("autor", "categoria")
    serializer_class = NoticiaSerializer
    permission_classes = [DjangoModelPermissions]


class CategoriaListaView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Categoria
    permission_required = "noticias.view_categoria"


class CategoriaDetalleView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Categoria
    permission_required = "noticias.view_categoria"


class CategoriaCrearView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Categoria
    permission_required = "noticias.add_categoria"
    form_class = CategoriaForm
    success_url = reverse_lazy("noticias_web:categoria_lista")


class CategoriaEditarView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Categoria
    permission_required = "noticias.change_categoria"
    form_class = CategoriaForm
    success_url = reverse_lazy("noticias_web:categoria_lista")


class CategoriaEliminarView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Categoria
    permission_required = "noticias.delete_categoria"
    success_url = reverse_lazy("noticias_web:categoria_lista")


class AutorListaView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Autor
    permission_required = "noticias.view_autor"


class AutorDetalleView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Autor
    permission_required = "noticias.view_autor"


class AutorCrearView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Autor
    permission_required = "noticias.add_autor"
    form_class = AutorForm
    success_url = reverse_lazy("noticias_web:autor_lista")


class AutorEditarView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Autor
    permission_required = "noticias.change_autor"
    form_class = AutorForm
    success_url = reverse_lazy("noticias_web:autor_lista")


class AutorEliminarView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Autor
    permission_required = "noticias.delete_autor"
    success_url = reverse_lazy("noticias_web:autor_lista")


class NoticiaListaView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Noticia
    permission_required = "noticias.view_noticia"


class NoticiaDetalleView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Noticia
    permission_required = "noticias.view_noticia"


class NoticiaCrearView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Noticia
    permission_required = "noticias.add_noticia"
    form_class = NoticiaForm
    success_url = reverse_lazy("noticias_web:noticia_lista")


class NoticiaEditarView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Noticia
    permission_required = "noticias.change_noticia"
    form_class = NoticiaForm
    success_url = reverse_lazy("noticias_web:noticia_lista")


class NoticiaEliminarView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Noticia
    permission_required = "noticias.delete_noticia"
    success_url = reverse_lazy("noticias_web:noticia_lista")

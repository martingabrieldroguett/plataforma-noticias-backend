from django.urls import path

from . import views

app_name = "noticias_web"

urlpatterns = [
    path("categorias/", views.CategoriaListaView.as_view(), name="categoria_lista"),
    path("categorias/crear/", views.CategoriaCrearView.as_view(), name="categoria_crear"),
    path("categorias/<int:pk>/", views.CategoriaDetalleView.as_view(), name="categoria_detalle"),
    path("categorias/<int:pk>/editar/", views.CategoriaEditarView.as_view(), name="categoria_editar"),
    path("categorias/<int:pk>/eliminar/", views.CategoriaEliminarView.as_view(), name="categoria_eliminar"),
    path("autores/", views.AutorListaView.as_view(), name="autor_lista"),
    path("autores/crear/", views.AutorCrearView.as_view(), name="autor_crear"),
    path("autores/<int:pk>/", views.AutorDetalleView.as_view(), name="autor_detalle"),
    path("autores/<int:pk>/editar/", views.AutorEditarView.as_view(), name="autor_editar"),
    path("autores/<int:pk>/eliminar/", views.AutorEliminarView.as_view(), name="autor_eliminar"),
    path("noticias/", views.NoticiaListaView.as_view(), name="noticia_lista"),
    path("noticias/crear/", views.NoticiaCrearView.as_view(), name="noticia_crear"),
    path("noticias/<int:pk>/", views.NoticiaDetalleView.as_view(), name="noticia_detalle"),
    path("noticias/<int:pk>/editar/", views.NoticiaEditarView.as_view(), name="noticia_editar"),
    path("noticias/<int:pk>/eliminar/", views.NoticiaEliminarView.as_view(), name="noticia_eliminar"),
]

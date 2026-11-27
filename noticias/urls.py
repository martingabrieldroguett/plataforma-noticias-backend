from rest_framework.routers import DefaultRouter

from .views import AutorViewSet, CategoriaViewSet, NoticiaViewSet

router = DefaultRouter()
router.register("categorias", CategoriaViewSet)
router.register("autores", AutorViewSet)
router.register("noticias", NoticiaViewSet)

urlpatterns = router.urls

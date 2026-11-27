from django.contrib import admin
from django.contrib.auth.views import LoginView
from django.urls import include, path
from noticias import views

urlpatterns = [
    path("accounts/login/", LoginView.as_view(next_page="bienvenida"), name="login"),
    path('gestion/', include('noticias.web_urls')),
    path('api/', include('noticias.urls')),
    path('admin/', admin.site.urls),
    path('', views.bienvenida, name='bienvenida'),
    path('error/', views.pagina_error, name='error'),
]

# Le decimos a Django que use tu vista para los links rotos
handler404 = 'noticias.views.pagina_error'


# Plataforma de Noticias

Proyecto de Programación Backend de INACAP para gestionar categorías, autores y noticias. La Evaluación 3 incorpora formularios y vistas de Django para listar, consultar, crear, editar y eliminar registros. La API REST expone las mismas tres entidades.

## Instalación local

1. Crea el entorno con `python -m venv .venv` e instala las dependencias con `.venv/bin/python -m pip install -r requirements.txt`.
2. Copia `.env.example` a `.env`. Genera una clave con `.venv/bin/python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` y guárdala en `SECRET_KEY`.
3. Prepara una copia local de los tres scripts numerados de `sql/`. Sustituye la contraseña de ejemplo en el segundo y usa el mismo valor en `DB_PASSWORD`. Ejecuta los scripts en orden con una cuenta administradora de MariaDB/MySQL. El usuario de la aplicación se configura para conexiones locales.
4. Ejecuta `.venv/bin/python manage.py migrate` y `.venv/bin/python manage.py createsuperuser`.
5. Inicia Django con `.venv/bin/python manage.py runserver`. Abre `http://127.0.0.1:8000/`.

## Rutas y acceso

| Recurso | Interfaz web | API |
| --- | --- | --- |
| Categorías | `/gestion/categorias/` | `/api/categorias/` |
| Autores | `/gestion/autores/` | `/api/autores/` |
| Noticias | `/gestion/noticias/` | `/api/noticias/` |

La bienvenida es pública. Las vistas de gestión requieren sesión y permisos por operación. En la API, las cuentas autenticadas pueden consultar los recursos. Crear, modificar y eliminar requiere los permisos del modelo. Cada colección acepta GET y POST. La URL de detalle añade el identificador y una barra final, y acepta GET, PUT, PATCH y DELETE.

En una noticia se seleccionan autor, categoría y estado. Antes de eliminar un autor o una categoría, la vista indica cuántas noticias asociadas se eliminarán. Las capturas de la evaluación se encuentran en [el PDF de evidencias](evidencias_eva3.pdf).

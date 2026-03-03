from django.contrib import admin
from django.urls import path, include

# ------------------------------------------------------------
# URLS A NIVEL DE PROYECTO
# - Incluye las rutas de la app 'webapp'
# - Mantiene la ruta /admin/
# ------------------------------------------------------------

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('webapp.urls')),
]

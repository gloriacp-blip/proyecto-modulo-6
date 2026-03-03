from django.urls import path
from . import views

app_name = "webapp"

# ------------------------------------------------------------
# URLS A NIVEL DE APLICACIÓN (requerimiento)
# Cada path se asocia a una vista (views.py) que responde HTTP.
# ------------------------------------------------------------

urlpatterns = [
    path("", views.home, name="home"),
    path("acerca/", views.about, name="acerca"),
    path("contacto/", views.contact, name="contacto"),
    path("catalogo/<slug:slug>/", views.item_detail, name="item"),
]

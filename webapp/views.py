from django.shortcuts import render, redirect

# ------------------------------------------------------------
# VISTAS (requerimiento)
# Una vista es una función que recibe una request HTTP y devuelve
# una respuesta (por ejemplo, renderizando un template).
# ------------------------------------------------------------

from django.urls import reverse
from django.contrib import messages
from .models import ContactMessage

# Catálogo simple (contenido dinámico)
MOVIES = [
    {
        "slug": "spiderverse",
        "title": "Spider‑Verse",
        "year": 2018,
        "genre": "Animación • Aventura",
        "desc": "Una aventura multiversal llena de color y ritmo.",
        "emoji": "🕸️",
    },
    {
        "slug": "interstellar",
        "title": "Interstellar",
        "year": 2014,
        "genre": "Ciencia ficción • Drama",
        "desc": "Viajes espaciales, tiempo y decisiones difíciles.",
        "emoji": "🚀",
    },
    {
        "slug": "coco",
        "title": "Coco",
        "year": 2017,
        "genre": "Animación • Música",
        "desc": "Familia, recuerdos y música en el Día de Muertos.",
        "emoji": "🎸",
    },
    {
        "slug": "harry-potter-1",
        "title": "Harry Potter y la Piedra Filosofal",
        "year": 2001,
        "genre": "Fantasía • Aventura",
        "desc": "El inicio de una historia mágica en Hogwarts.",
        "emoji": "🪄",
    },
]

def home(request):
    # Responde a GET / (catálogo). Renderiza template con datos dinámicos.
    context = {
        "site_name": "CineBodega",
        "headline": "Catálogo de pelis",
        "subheadline": "Explora títulos, abre el detalle y guarda tus mensajes en contacto.",
        "items": MOVIES,
    }
    return render(request, "webapp/home.html", context)

def about(request):
    # Responde a GET /acerca/ (información del sitio).
    # Contenido dinámico (lista)
    team = [
        {"name": "Curaduría", "role": "Selección de títulos"},
        {"name": "Diseño", "role": "Experiencia y estilo"},
        {"name": "Soporte", "role": "Ayuda y mejoras"},
    ]
    context = {
        "site_name": "CineBodega",
        "title": "Acerca",
        "team": team,
        "mission": "Reunir recomendaciones simples en un catálogo liviano y fácil de navegar.",
    }
    return render(request, "webapp/about.html", context)

def item_detail(request, slug):
    # Responde a GET /catalogo/<slug>/ (detalle dinámico por parámetro).
    item = next((m for m in MOVIES if m["slug"] == slug), None)
    context = {"site_name": "CineBodega", "item": item}
    return render(request, "webapp/item_detail.html", context)

def contact(request):
    # Responde a GET (mostrar formulario) y POST (guardar en base de datos).
    if request.method == "POST":
        name = (request.POST.get("name") or "").strip()
        email = (request.POST.get("email") or "").strip()
        message = (request.POST.get("message") or "").strip()

        if not name or not email or not message:
            messages.error(request, "Completa todos los campos.")
            return redirect(reverse("webapp:contacto"))

        ContactMessage.objects.create(name=name, email=email, message=message)
        messages.success(request, "¡Listo! Tu mensaje quedó guardado.")
        return redirect(reverse("webapp:contacto"))

    context = {"site_name": "CineBodega", "title": "Contacto"}
    return render(request, "webapp/contact.html", context)

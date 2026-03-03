from django.db import models

# ------------------------------------------------------------
# MODELOS (extra útil)
# Definen la estructura de datos que se guarda en la base de datos.
# Se crean las tablas con: python manage.py migrate
# ------------------------------------------------------------


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}>"

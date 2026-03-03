from django.contrib import admin
from .models import ContactMessage

# Admin Django (requerimiento opcional): permite ver/gestionar registros en /admin/

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at")
    search_fields = ("name", "email", "message")
    list_filter = ("created_at",)

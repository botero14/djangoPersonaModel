from django.contrib import admin
from .models import Persona


@admin.register(Persona)
class PersonaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "correo", "edad", "altura", "nacionalidad")
    list_filter = ("nombre", "nacionalidad")
    ordering = ("nombre", "apellido")
    search_fields = ("nombre", "apellidos")

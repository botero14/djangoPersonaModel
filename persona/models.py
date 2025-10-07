from django.db import models


nacioalidades = (("CO", "Colombia"), ("VE", "Venezuela"))


# Create your models here.
class Persona(models.Model):
    """Persona ID (01)
    Nombre
    Apellido
    Correo
    Edad
    Altura
    Nacionalidad"""

    nombre = models.CharField(max_length=100, null=False, blank=False)
    apellido = models.CharField(max_length=100, null=False, blank=False)
    correo = models.EmailField(null=False, blank=False)
    edad = models.IntegerField(default=18, blank=True)
    altura = models.FloatField(null=False, blank=False)
    nacionalidad = models.CharField(max_length=2, choices=nacioalidades)

    class Meta:
        verbose_name = "Persona"
        verbose_name_plural = "Personas"
        ordering = ["nombre", "apellido"]

    def __str__(self):
        return f"{self.nombre}, Correo: {self.correo}"

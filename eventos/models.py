from django.db import models
from django.conf import settings
from django.core.validators import MinLengthValidator


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Evento(models.Model):
    titulo = models.CharField(
        max_length=200,
        validators=[MinLengthValidator(3)]
    )
    descripcion = models.TextField(
        validators=[MinLengthValidator(10)]
    )
    lugar = models.CharField(max_length=150)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    etiquetas = models.ManyToManyField(
        Etiqueta,
        blank=True
    )

    organizador = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.titulo
from django.db import models

# Create your models here.

class Postulante(models.Model):
    Nombre = models.CharField(max_length=100)
    Apellido= models.CharField(max_length=50)
    age = models.PositiveSmallIntegerField()
    activo = models.BooleanField(default=True)
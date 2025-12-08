from django.db import models

# Create your models here.

class Casino(models.Model):
    nombre = models.CharField(max_length=12)
    apellido = models.CharField(max_length=12)
    email = models.EmailField(unique=True)
    telefono = models.IntegerField(null=True)


class Saldo(models.Model):
    saldo = models.IntegerField(default=0)
    UsuarioS = models.ForeignKey (Casino, on_delete=models.PROTECT)
    
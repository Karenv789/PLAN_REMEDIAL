from django.db import models

class EquipoInformatico(models.Model):
    ESTADOS = [('operativo', 'Operativo'), ('mantenimiento', 'En Mantenimiento'), ('baja', 'De Baja')]
    
    nombre = models.CharField(max_length=100, verbose_name="Tipo de Equipo (Ej. PC, Laptop)")
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    serial = models.CharField(max_length=50, unique=True)
    caracteristicas = models.TextField(verbose_name="Especificaciones")
    estado = models.CharField(max_length=20, choices=ESTADOS, default='operativo')
    foto = models.ImageField(upload_to='equipos/', null=True, blank=True)

    def _str_(self):
        return f"{self.nombre} - {self.serial}"

# Create your models here.

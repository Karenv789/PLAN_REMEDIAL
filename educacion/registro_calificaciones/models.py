from django.db import models

class Estudiante(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    cedula = models.CharField(max_length=10, unique=True)
    grado = models.CharField(max_length=50)

    def _str_(self):
        return f"{self.apellidos} {self.nombres}"

class Calificacion(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    materia = models.CharField(max_length=50)
    unidad = models.CharField(max_length=50, verbose_name="Unidad o Parcial")
    nota = models.DecimalField(max_digits=4, decimal_places=2)
    
    def _str_(self):
        return f"{self.estudiante} - {self.materia}: {self.nota}"
# Create your models here.

from django.db import models

class EvaluacionAccesibilidad(models.Model):
    area_evaluada = models.CharField(max_length=100, verbose_name="Lugar Evaluado")
    fecha_evaluacion = models.DateField(auto_now_add=True)
    evaluador = models.CharField(max_length=100)

    # Normas Físicas
    cumple_rampas = models.BooleanField(default=False, verbose_name="Rampas adecuadas")
    cumple_puertas = models.BooleanField(default=False, verbose_name="Ancho puertas >90cm")
    
    # Normas Visuales/Señalética
    cumple_senaletica = models.BooleanField(default=False, verbose_name="Señalética clara")
    cumple_braille = models.BooleanField(default=False, verbose_name="Señalética Braille")

    # Tecnologías Inclusivas
    cumple_software = models.BooleanField(default=False, verbose_name="Lectores de pantalla")
    
    observaciones = models.TextField(blank=True)

    def _str_(self):
        return f"Auditoría: {self.area_evaluada}"
# Create your models here.

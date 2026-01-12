from django.contrib import admin
from .models import EvaluacionAccesibilidad

class AccesibilidadAdmin(admin.ModelAdmin):
    list_display = ('area_evaluada', 'fecha_evaluacion', 'evaluador')
    list_filter = ('fecha_evaluacion',)
    
    # Esto organiza el formulario en secciones visuales
    fieldsets = (
        ('Información de la Auditoría', {
            'fields': ('area_evaluada', 'evaluador')
        }),
        ('Normativa de Accesibilidad Física', {
            'fields': ('cumple_rampas', 'cumple_puertas'),
            'description': 'Verificación de infraestructura según normas INEN/Conadis.'
        }),
        ('Normativa de Señalética y Comunicación', {
            'fields': ('cumple_senaletica', 'cumple_braille'),
        }),
        ('Tecnologías de Apoyo (Software/Hardware)', {
            'fields': ('cumple_software',),
        }),
        ('Conclusiones', {
            'fields': ('observaciones',)
        }),
    )

admin.site.register(EvaluacionAccesibilidad, AccesibilidadAdmin)

# Register your models here.

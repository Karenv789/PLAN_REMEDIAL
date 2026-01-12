from django.contrib import admin
from .models import Estudiante, Calificacion

class CalificacionAdmin(admin.ModelAdmin):
    # Columnas que se ven en la lista
    list_display = ('estudiante', 'materia', 'unidad', 'nota')
    # Filtros laterales para buscar rápido
    list_filter = ('materia', 'unidad')
    # Barra de búsqueda
    search_fields = ('estudiante_nombres', 'estudiante_apellidos', 'materia')

class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('apellidos', 'nombres', 'cedula', 'grado')
    search_fields = ('cedula', 'apellidos')

admin.site.register(Estudiante, EstudianteAdmin)
admin.site.register(Calificacion, CalificacionAdmin)
# Register your models here.
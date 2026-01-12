from django.contrib import admin
from .models import EquipoInformatico

class EquipoAdmin(admin.ModelAdmin):
    # Muestra columnas clave
    list_display = ('nombre', 'marca', 'modelo', 'serial', 'estado')
    # Filtro lateral por estado (Operativo, Baja, etc.)
    list_filter = ('estado', 'marca')
    # Buscador por serial o nombre
    search_fields = ('serial', 'nombre', 'marca')

admin.site.register(EquipoInformatico, EquipoAdmin)

# Register your models here.
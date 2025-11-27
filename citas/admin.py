from django.contrib import admin
from .models import Doctor, Paciente, Cita
from calificaciones.models import Calificacion


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "especialidad")
    search_fields = ("nombre", "especialidad")
    list_filter = ("especialidad",)


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "edad", "correo")
    search_fields = ("nombre", "correo")
    list_filter = ("edad",)


@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ("doctor", "paciente", "fecha", "hora")
    list_filter = ("doctor", "fecha")
    search_fields = ("paciente__nombre", "doctor__nombre")
    date_hierarchy = "fecha"


@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ("nombre", "calificacion", "fecha")
    list_filter = ("calificacion", "fecha")
    search_fields = ("nombre", "comentario")

admin.site.site_header = "Panel de Administración - Agenda Médica"
admin.site.site_title = "Admin de Agenda Médica"
admin.site.index_title = "Gestión de Doctores, Pacientes, Citas y Calificaciones"

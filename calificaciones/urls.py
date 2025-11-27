from django.urls import path
from . import views

urlpatterns = [
    path("", views.historial_calificaciones, name="historial_calificaciones"),
    path("agregar/", views.agregar_calificacion, name="agregar_calificacion"),
]


from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("doctor/<int:doctor_id>/", views.detalle_doctor, name="detalle_doctor"),
    path("nueva-cita/", views.nueva_cita, name="nueva_cita"),

]

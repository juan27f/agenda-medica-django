from django.shortcuts import render, redirect
from .forms import CalificacionForm
from cita_medica.mongo_connection import get_mongo_db

def agregar_calificacion(request):
    if request.method == "POST":
        form = CalificacionForm(request.POST)
        if form.is_valid():
            db = get_mongo_db()
            calificaciones = db.calificaciones

            calificaciones.insert_one({
                "nombre": form.cleaned_data["nombre"],
                "comentario": form.cleaned_data["comentario"],
                "calificacion": form.cleaned_data["calificacion"]
            })

            return redirect("historial_calificaciones")
    else:
        form = CalificacionForm()

    return render(request, "calificaciones/agregar_calificacion.html", {"form": form})


def historial_calificaciones(request):
    db = get_mongo_db()
    calificaciones = db.calificaciones.find().sort("_id", -1)

    return render(request, "calificaciones/historial_calificaciones.html", {"calificaciones": calificaciones})

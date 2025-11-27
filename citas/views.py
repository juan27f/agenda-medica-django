from django.shortcuts import render, get_object_or_404, redirect
from .models import Doctor, Paciente, Cita 
from .forms import CitaForm



def index(request):
    doctores = Doctor.objects.all()
    return render(request, "citas/index.html", {"doctores": doctores})

def detalle_doctor(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    citas = Cita.objects.filter(doctor=doctor)
    return render(request, "citas/detalle_doctor.html", {"doctor": doctor, "citas": citas})

def nueva_cita(request):
    if request.method == "POST":
        form = CitaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = CitaForm()
    return render(request, "citas/nueva_cita.html", {"form": form})

def handler404(request, exception):
    return render(request, "citas/404.html", status=404)



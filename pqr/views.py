from django.views.generic import CreateView, ListView
from django.urls import reverse_lazy
from .models import PQR

class PQRCreateView(CreateView):
    model = PQR
    template_name = "pqr/pqr_crear.html"
    fields = ['nombre', 'correo', 'tipo', 'mensaje']
    success_url = reverse_lazy("pqr_list")

class PQRListView(ListView):
    model = PQR
    template_name = "pqr/pqr_list.html"
    context_object_name = "pqrs"
    ordering = ["-fecha"]

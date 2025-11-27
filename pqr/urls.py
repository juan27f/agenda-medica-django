from django.urls import path
from .views import PQRCreateView, PQRListView

urlpatterns = [
    path("crear/", PQRCreateView.as_view(), name="pqr_crear"),
    path("lista/", PQRListView.as_view(), name="pqr_list"),
]

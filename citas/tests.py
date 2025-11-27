from django.test import TestCase
from django.urls import reverse
from datetime import date, time
from .models import Doctor, Paciente, Cita


class ModeloTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            nombre="Juan Pérez",
            especialidad="Cardiología"
        )
        self.paciente = Paciente.objects.create(
            nombre="Ana López",
            edad=30,
            correo="ana@gmail.com"
        )
        self.cita = Cita.objects.create(
            doctor=self.doctor,
            paciente=self.paciente,
            fecha=date.today(),
            hora=time(10, 30),
            motivo="Revisión general"
        )

    def test_str_doctor(self):
        self.assertEqual(str(self.doctor), "Dr. Juan Pérez (Cardiología)")

    def test_str_paciente(self):
        self.assertEqual(str(self.paciente), "Ana López")

    def test_str_cita(self):
        esperado = f"Cita con {self.doctor.nombre} - {self.paciente.nombre} el {self.cita.fecha}"
        self.assertEqual(str(self.cita), esperado)

    def test_relacion_cita_doctor(self):
        self.assertEqual(self.cita.doctor.nombre, "Juan Pérez")

    def test_relacion_cita_paciente(self):
        self.assertEqual(self.cita.paciente.correo, "ana@gmail.com")


class VistasTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            nombre="Carolina Gómez",
            especialidad="Pediatría"
        )

    def test_index_status_code(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)

    def test_detalle_doctor_status_code(self):
        response = self.client.get(reverse("detalle_doctor", args=[self.doctor.id]))
        self.assertEqual(response.status_code, 200)

    def test_detalle_doctor_404(self):
        response = self.client.get(reverse("detalle_doctor", args=[9999]))
        self.assertEqual(response.status_code, 404)

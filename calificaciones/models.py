from django.db import models

class Calificacion(models.Model):
    nombre = models.CharField(max_length=100)
    comentario = models.TextField()
    calificacion = models.IntegerField(choices=[(i, i) for i in range(1, 11)])
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.calificacion}/10"
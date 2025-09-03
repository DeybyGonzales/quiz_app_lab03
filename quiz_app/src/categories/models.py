from django.db import models
from quiz.models import Exam  # importamos el modelo Exam

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)  # se puede usar un nombre de ícono (ej: "📘")

    # Relación muchos a muchos con Exam
    exams = models.ManyToManyField(Exam, related_name="categories", blank=True)

    def __str__(self):
        return self.name

    def exam_count(self):
        """Retorna la cantidad de exámenes asociados a esta categoría."""
        return self.exams.count()

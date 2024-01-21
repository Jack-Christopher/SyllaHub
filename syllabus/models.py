import os
from django.conf import settings
from django.db import models

class Course(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255, verbose_name='Nombre')
    semester = models.IntegerField(verbose_name='Semestre', default=0)

    def __str__(self):
        return self.name

class Syllabus(models.Model):
    id = models.AutoField(primary_key=True)
    author = models.ForeignKey('auth.User', on_delete=models.CASCADE, verbose_name='Autor', default=-1)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name='Curso')
    teacher = models.CharField(max_length=255, verbose_name='Docente')
    academic_period = models.CharField(max_length=8, verbose_name='Periodo Académico', default='')

    file = models.FileField(upload_to='syllabus/files/', verbose_name='Archivo')
    file_type = models.CharField(max_length=64, verbose_name='Tipo de Archivo')
    file_size = models.IntegerField(verbose_name='Tamaño de Archivo (bytes)')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Fecha de Actualización')

    def __str__(self):
        return f"{self.course} in {self.academic_period} by {self.teacher}"

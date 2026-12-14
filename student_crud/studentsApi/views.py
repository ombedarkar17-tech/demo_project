from django.shortcuts import render
from rest_framework import viewsets
from .models import StudentEntity
from .Serializer import studentEntitySerializer

# Create your views here.
class StudentEntityViewSet(viewsets.ModelViewSet):
    queryset = StudentEntity.objects.all()
    serializer_class = studentEntitySerializer
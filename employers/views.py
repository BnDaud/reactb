from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Employers
from .serials import EmployerSerial
# Create your views here.


class EmployerView(ModelViewSet):
    serializer_class = EmployerSerial
    queryset = Employers.objects.all()
    
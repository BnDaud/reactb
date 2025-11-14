from rest_framework.serializers import ModelSerializer
from .models import Employers


class EmployerSerial(ModelSerializer):
    class Meta :
        model = Employers
        fields = "__all__"


from rest_framework import serializers
from apps.casinone.models import Casino
from .models import Casino, Saldo

class CasinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Casino
        fields = [
            'nombre',
            'apellido',
            'email',
            'telefono',
            'saldo',
        ]

class ErrorValidacion(serializers.ValidationError):
    class Meta:
        model = Casino
        fields = '__all__'

class SaldoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Saldo
        fields = '__all__'
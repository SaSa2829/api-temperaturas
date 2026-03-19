# temperatures/serializers.py
from rest_framework import serializers
from .models import CityTemperature

class CityTemperatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = CityTemperature
        fields = '__all__' # Incluye city, temperature, y last_updated
        # El last_updated es de solo lectura por defecto gracias al auto_now=True del modelo
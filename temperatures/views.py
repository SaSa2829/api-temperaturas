# temperatures/views.py
from  rest_framework import viewsets, permissions
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import CityTemperature
from .serializers import CityTemperatureSerializer

class CityTemperatureViewSet(viewsets.ModelViewSet):
    """
    Controlador para gestionar las temperaturas de las ciudades.
    """
    queryset = CityTemperature.objects.all().order_by('city')
    serializer_class = CityTemperatureSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    @swagger_auto_schema(
        operation_description="Obtiene la lista completa de las temperaturas registradas. Cualquiera puede leer estos datos (No requiere Token).",
        responses={200: CityTemperatureSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Registra una nueva ciudad y su temperatura. Requiere autenticación (Enviar el Token de administrador en el Header).",
        request_body=CityTemperatureSerializer,
        responses={201: CityTemperatureSerializer}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
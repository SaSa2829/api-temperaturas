# weather_api/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken import views as auth_views
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from temperatures.views import CityTemperatureViewSet

# Configuración principal de la documentación Swagger
schema_view = get_schema_view(
   openapi.Info(
      title="API de Temperaturas de Ciudades",
      default_version='v1',
      description="Documentación interactiva de la API RESTful para consultar y registrar temperaturas. Creado para la Sumativa 4.",
      contact=openapi.Contact(email="sauljoselarez@gmail.com"), # ¡Aquí puedes poner tu correo real si quieres!
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

# Enrutador de la API
router = DefaultRouter()
router.register(r'temperatures', CityTemperatureViewSet, basename='temperature')

# Lista de URLs
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/api-token-auth/', auth_views.obtain_auth_token, name='api_token_auth'),
    
    # Nuevas rutas mágicas para la documentación
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
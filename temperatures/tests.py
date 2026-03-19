# temperatures/tests.py
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import CityTemperature

class CityTemperatureTests(APITestCase):
    
    def setUp(self):
        # Preparamos un usuario de prueba para testear la autenticación
        self.user = User.objects.create_user(username='admin_prueba', password='password123')
        
        # Preparamos un registro en la base de datos de prueba
        self.city_temp = CityTemperature.objects.create(city='Ciudad Guayana', temperature='34.50')
        
        # La URL que el router generó automáticamente para la lista
        self.url = reverse('temperature-list') 

    def test_get_temperatures_public(self):
        # Comprobamos que cualquier persona puede leer (GET) sin estar autenticada
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_temperature_unauthenticated_fails(self):
        # Comprobamos que un intento de crear (POST) sin token es rechazado
        data = {'city': 'Caracas', 'temperature': '28.00'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_temperature_authenticated_success(self):
        # Comprobamos que al autenticarse sí se puede crear el registro
        self.client.force_authenticate(user=self.user)
        data = {'city': 'Mérida', 'temperature': '18.50'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
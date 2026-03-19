# temperatures/models.py
from django.db import models

class CityTemperature(models.Model):
    # CharField con unique=True para no repetir ciudades
    city = models.CharField(max_length=100, unique=True, verbose_name="Ciudad")
    
    # DecimalField ideal para temperaturas (ej: 34.50)
    temperature = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Temperatura")
    
    # auto_now=True actualiza la fecha y hora cada vez que se guarda/modifica el registro
    last_updated = models.DateTimeField(auto_now=True, verbose_name="Última actualización")

    def __str__(self):
        # Para que en el panel de admin se lea amigable, ej: "Ciudad Guayana - 34.50°C"
        return f"{self.city} - {self.temperature}°C"
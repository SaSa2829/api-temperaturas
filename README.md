# Documentación Automática de API RESTful con Swagger

Esta es la entrega correspondiente a la Sumativa 4, donde se implementó `drf-yasg` para generar la documentación automática de la API de Temperaturas de Ciudades.

## Configuración y Herramientas

- **Framework:** Django REST Framework
- **Documentación:** drf-yasg (Swagger UI)
- **Seguridad:** Autenticación por Token

## Pruebas de los Endpoints desde Swagger UI

A continuación, se presentan las evidencias del funcionamiento y la seguridad de la API probadas directamente desde la interfaz interactiva de Swagger:

### 1. Prueba de Lectura Exitosa (GET)

Se demuestra que el endpoint público permite listar los registros correctamente, devolviendo un estado HTTP 200 y el JSON con los datos.
![Prueba GET](docs/captura_get.png)

### 2. Prueba de Seguridad (POST sin Token)

Se evidencia que el endpoint protegido rechaza la inserción de datos cuando no se proveen las credenciales de administrador, devolviendo el código de seguridad HTTP 401.
![Prueba POST](docs/captura_post.png)

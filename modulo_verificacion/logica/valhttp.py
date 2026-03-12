# Archivo para testear la respuesta de los sitios
# Iniciando librerias necesarias
import requests
from modulo_verificacion.models import SitioWeb
from django.utils import timezone

# Creando clase con pruebas
class Test:

    # Funciona para realizar pruebas a sitios web
    def prueba_sitio():
        # Extrayendo enlaces 
        sitios = SitioWeb.objects.filter(estado=True)

        # Inciando archivo para devolver
        datos =[]
        x = {}
        z = {}
        # Iniciando pruebas de comunicación
        for sitio in sitios:
            # Haciendo prueba y agregando informacion necesaria
            
            try:
                # Enviando peticion
                respuesta = requests.get(sitio.url_sitio, timeout=10)

                # Agregando prueba a la lista
                x = {
                    'url': sitio.url_sitio,
                    'nombre': sitio.nombre_sitio,
                    'latencia': ("{:.2f}".format(respuesta.elapsed.microseconds / 1000)),
                    'status_code': respuesta.status_code,
                    'ultima_revision': timezone.now(),
                }
            
            except requests.exceptions.RequestException as e:
                z.append(e)
            
            
            datos.append(x)
        return datos


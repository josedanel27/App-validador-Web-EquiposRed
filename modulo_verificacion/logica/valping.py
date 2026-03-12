# Archivo para testear la respuesta de los sitios
# Iniciando librerias necesarias
from ping3 import ping
from modulo_verificacion.models import DireccionIP, Proyecto

# Creando clase con pruebas
class TestPing:

    # Funciona para realizar pruebas a sitios web
    def prueba_ip():

        # Iniciando variable de retorno de datos
        datos = []

        # Extrayendo enlaces 
        ips = DireccionIP.objects.filter(estado=True)
        
        for ip in ips:

            # Enviando ping
            pg = ping(ip.ip_equipo)

            #Validacion y creacion de tabla de datos
            if pg is None:
                x = {
                    'nombre_equipo': ip.nombre_equipo,
                    'ip_equipo': ip.ip_equipo,
                    'estado': False,
                    'ms': 0,
                    'id_proyecto': {Proyecto.objects.filter(id=ip.id_proyecto) }
                }
            elif pg is False:
                x = {
                    'nombre_equipo': ip.nombre_equipo,
                    'ip_equipo': ip.ip_equipo,
                    'estado': False,
                    'ms': 0,
                    'id_proyecto': {Proyecto.objects.filter(id=ip.id_proyecto) }
                }
            
            else:
                x = {
                    'nombre_equipo': ip.nombre_equipo,
                    'ip_equipo': ip.ip_equipo,
                    'estado': True,
                    'ms': ("{:.3f}".format(pg * 1000)),
                    'id_proyecto': {Proyecto.objects.filter(id=ip.id_proyecto_id) }
                }
            
            # Agregando datos obtenidos a arreglo a devolver
            datos.append(x)
        
        return datos


    
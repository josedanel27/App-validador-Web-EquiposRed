from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings # Importante para referenciar el modelo de usuario


# Clase para el modelo del usuario
class Usuario(AbstractUser):
    # Definimos los roles posibles
    class Roles(models.IntegerChoices):
        ADMIN = 1, 'Administrador'
        USUARIO = 2, 'Usuario Estándar'

    # Campos adicionales a los que ya trae AbstractUser
    nombre_completo = models.CharField(max_length=255, verbose_name="Nombre")
    estado = models.BooleanField(default=True)
    rol = models.IntegerField(choices=Roles.choices, default=Roles.USUARIO)

    def __str__(self):
        return f"{self.username} - {self.get_rol_display()}"




# Clase para anuncios del tablon
class Anuncio(models.Model):
    # Django crea el ID (Primary Key) automáticamente, no hace falta declararlo.
    
    nombre = models.CharField(max_length=200, verbose_name="Nombre del Anuncio")
    descripcion = models.TextField(verbose_name="Descripción")
    fecha_evento = models.DateTimeField(verbose_name="Fecha del Evento")
    estado = models.BooleanField(default=True, verbose_name="¿Está activo?")
    
    # Relación con el Usuario
    # Usamos settings.AUTH_USER_MODEL para que siempre apunte a tu modelo personalizado
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='anuncios',
        verbose_name="Usuario creador"
    )

    class Meta:
        verbose_name = "Anuncio"
        verbose_name_plural = "Anuncios"
        ordering = ['-fecha_evento'] # Ordena del más reciente al más antiguo

    def __str__(self):
        return f"{self.nombre} - {self.usuario.username}"


# Clase para proyecto
class Proyecto(models.Model):

    nombre = models.CharField(max_length=150, verbose_name="Nombre del Proyecto")
    estado = models.BooleanField(default=True, verbose_name="¿Está activo?")

    class Meta:
        verbose_name = "Proyecto"
        verbose_name_plural = "Proyectos"

    def __str__(self):
        return self.nombre
    

# Clase para las IP
class DireccionIP(models.Model):
    nombre_equipo = models.CharField(
        max_length=100, 
        verbose_name="Nombre del Equipo"
    )
    
    ip_equipo = models.CharField(
        max_length=34, 
        verbose_name="Dirección IP"
    )
    
    estado = models.BooleanField(
        default=True, 
        verbose_name="Activo/En línea"
    )

    # Relación con la tabla Proyecto
    # Si borras el proyecto, se borran sus IPs relacionadas (CASCADE)
    id_proyecto = models.ForeignKey(
        'Proyecto', 
        on_delete=models.CASCADE,
        related_name='ips',
        verbose_name="Proyecto Asociado"
    )
    
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Dirección IP"
        verbose_name_plural = "Direcciones IP"

    def __str__(self):
        return f"{self.nombre_equipo} -> {self.ip_equipo} (Proj: {self.id_proyecto.nombre})"
    

# Modelo para sitios web
class SitioWeb(models.Model):
    # Django crea el ID automáticamente
    
    nombre_sitio = models.CharField(
        max_length=150, 
        verbose_name="Nombre del Sitio"
    )
    
    # URLField valida automáticamente el formato de la URL
    url_sitio = models.URLField(
        max_length=255, 
        verbose_name="URL del Sitio"
    )
    
    estado = models.BooleanField(
        default=True, 
        verbose_name="Activo / En línea"
    )

    # Relación con el modelo Proyecto
    id_proyecto = models.ForeignKey(
        'Proyecto', 
        on_delete=models.CASCADE,
        related_name='sitios_web',
        verbose_name="Proyecto Asociado"
    )
    
    # Útil para auditoría básica
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Sitio Web"
        verbose_name_plural = "Sitios Web"

    def __str__(self):
        return f"{self.nombre_sitio} ({self.url_sitio})"
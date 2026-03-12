"""
URL configuration for Validador2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from modulo_verificacion import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_views, name="login"),
    path('dashboard/',views.dashboard, name="dash"),
    path('logout/', LogoutView.as_view(), name='logout'),
    # Vistas hijas
    path('inicio/', views.inicio, name='inicio'),
    path('sitios/', views.sitios, name="sitios"),
    path('equipos/', views.equipos, name="equipos"),
    path('registros/', views.registrar, name="registros"),
    path('gestion/', views.gestion, name="gestion"),

    # Sub paginas de registrar
    path('registrar/addequipo/', views.equipo_nuevo, name="addequipo"),
    path('registrar/addproyecto/', views.nuevo_proyecto, name="addproyecto"),
    path('registrar/addanuncio/', views.nuevo_anuncio, name="addanuncio"),
    path('registrar/addsitio', views.nuevo_sitio, name="addsitio"),
    path('registrar/addusuario', views.nuevo_usuario, name="addusuario"),

    # Sub paginas de lista de elementos
    # Equipos
    path('gestion/equipos/', views.lista_equipos, name="lista_equipos"),
    path('gestion/delequipos/<int:pk>', views.desactivar_equipo, name="borrarequipos"),
    # Proyectos
    path('gestion/proyectos/', views.lista_proyectos, name="lista_proyectos"),
    path('gestion/delproyecto/<int:pk>', views.desactivar_proyecto, name="delproyecto"),
    # Sitios
    path('gestion/sitios/', views.lista_sitios, name="lista_sitios"),
    path('gestion/delsitios/<int:pk>', views.desactivar_sitio, name="delsitios"),
    # Anuncios
    path('gestion/anuncios/', views.lista_anuncios, name="lista_anuncios"),
    path('gestion/delanuncios/<int:pk>', views.desactivar_anuncio, name="delanuncios"),
    # Usuarios
    path('gestion/usuarios/', views.lista_usuarios, name="lista_usuarios"),
    path('gestion/delusuario/<int:pk>', views.desactivar_usuario, name="delusuario"),
    #path('', views., name="")
]

# Manejo de errores
handler404 = views.view404

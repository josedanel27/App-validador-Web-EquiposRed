from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.utils import timezone # temporal para datos de prueba
from django.contrib import messages
from .forms import EquipoRedForm, ProyectoForm, AnuncioForm, SitioWebForm, RegistroUsuarioForm
from .models import DireccionIP, Proyecto, SitioWeb, Anuncio, Usuario
from .logica.valhttp import Test
from .logica.valping import TestPing


# Inciando clase de prueba http
htt = Test
ping = TestPing

# Vista de inicio de sesion
def login_views(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('inicio')
    else:
        form = AuthenticationForm()
    return render(request, 'modulo_verificacion/login.html', {'form': form})


# Vista dashboard
@login_required
def dashboard(request):
    return render(request, 'modulo_verificacion/dash.html')

# Vista hija inicio
@login_required
def inicio(request):
    #Extrayendo data para alimentar la vista
    equipos = DireccionIP.objects.count()
    sitios = SitioWeb.objects.count()
    anuncio = Anuncio.objects.all()

    # Creando metodo para enviarlo al fronted
    info = {
        'sitios': sitios,
        'equipos': equipos,
    }
    return render(request, 'modulo_verificacion/inicio.html', {'info': info, 'mantenimientos': anuncio})

# Vista hija de los sitios web
@login_required
def sitios(request):
    # Datos para prueba de visualización
    """
    sitios_data = [
        {
            'nombre': 'Portal Corporativo',
            'url': 'https://empresa.com',
            'status_code': 200,
            'latencia': 120,
            'ultima_revision': timezone.now()
        },
        {
            'nombre': 'API de Pagos',
            'url': 'https://api.pagos.com/v1',
            'status_code': 200,
            'latencia': 450,
            'ultima_revision': timezone.now()
        },
        {
            'nombre': 'Servidor de Archivos',
            'url': 'https://files.storage.net',
            'status_code': 500,
            'latencia': 0,
            'ultima_revision': timezone.now()
        }]"""
    sitios_data = htt.prueba_sitio()
    return render(request, 'modulo_verificacion/estado_sitio.html', {'sitios': sitios_data})

# Vista hija de los equipos de red
@login_required
def equipos(request):
    # Datos de pruebas
    """
    equipos_data = [
        {
            'nombre_equipo': 'Router Principal - Piso 1',
            'ip_equipo': '192.168.1.1',
            'estado': True,
            'ms': 1,
            'id_proyecto': {'nombre_proyecto': 'Sede Central'}
        },
        {
            'nombre_equipo': 'Switch Distribución POE',
            'ip_equipo': '192.168.1.10',
            'estado': True,
            'ms': 14,
            'id_proyecto': {'nombre_proyecto': 'Sede Central'}
        },
        {
            'nombre_equipo': 'Enlace Microondas (Backup)',
            'ip_equipo': '10.0.5.2',
            'estado': True,
            'ms': 125, # Resaltará en amarillo por latencia alta
            'id_proyecto': {'nombre_proyecto': 'Sucursal Norte'}
        },
        {
            'nombre_equipo': 'Cámara Seguridad Exterior',
            'ip_equipo': '192.168.50.22',
            'estado': False, # Resaltará en rojo (Caído)
            'ms': 0,
            'id_proyecto': {'nombre_proyecto': 'Vigilancia'}
        },
        {
            'nombre_equipo': 'Access Point Pasillo 4',
            'ip_equipo': '172.16.0.45',
            'estado': True,
            'ms': 8,
            'id_proyecto': {'nombre_proyecto': 'Sede Central'}
        }
    ]"""
    equipos_data = ping.prueba_ip()
    return render(request, 'modulo_verificacion/equipo_red.html', {"equipos": equipos_data})


# Vista hija registrar nuevos
@login_required
def registrar(request):
    return render(request, 'modulo_verificacion/view_registro.html')

# Vista hija para gestion
@login_required
def gestion(request):
    return render(request, 'modulo_verificacion/gestion.html')

# Vista agregar equipo IP
@login_required
def equipo_nuevo(request):
    if request.method == 'POST':
        form = EquipoRedForm(request.POST) # Llenamos el form con lo que envió el usuario
        if form.is_valid():
            form.save() # ¡Magia! Django guarda el registro en la base de datos
            messages.success(request, "Equipo registrado!")
            return redirect('lista_equipos') # Redirige tras el éxito
    else:
        form = EquipoRedForm() # Formulario vacío para la primera vez
        
    return render(request, 'modulo_verificacion/form_generico.html', {'form': form, 'titulo': 'Registrar Equipo'})


# Vista de agregar proyecto
@login_required
def nuevo_proyecto(request):
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Proyecto creado exitosamente!')
            return redirect('lista_proyectos') 
    else:
        form = ProyectoForm()
        
    return render(request, 'modulo_verificacion/form_generico.html', {
        'form': form, 
        'titulo': 'Crear Nuevo Proyecto',
        'descripcion': 'Los proyectos permiten agrupar equipos de red y sitios web por categorías.'
    })


# Vista para agregar nuevo anuncio
@login_required
def nuevo_anuncio(request):
    if request.method == 'POST':
        form = AnuncioForm(request.POST)
        if form.is_valid():
            # commit=False crea el objeto pero no lo guarda aún en la DB
            anuncio = form.save(commit=False)
            # Asignamos el usuario logueado automáticamente
            anuncio.usuario = request.user 
            anuncio.save()
            return redirect('dashboard') # O a la lista de mantenimientos
    else:
        form = AnuncioForm()
    
    return render(request, 'modulo_verificacion/form_generico.html', {
        'form': form,
        'titulo': 'Programar Mantenimiento',
        'descripcion': 'Crea un aviso para que todo el equipo esté al tanto de las actividades planificadas.'
    })

@login_required
def nuevo_sitio(request):
    if request.method == "POST":
        form = SitioWebForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Se agrego el nuevo sitio!")
            return redirect('lista_sitios')
    
    else:
        form = SitioWebForm()
    
    return render(request, 'modulo_verificacion/form_generico.html', {
        'form': form,
        'titulo': 'Agregar Nuevo Sitio Web',
        'descripcion': 'Configura una nueva URL para el monitoreo automático de disponibilidad y latencia.'
    })

@staff_member_required
def nuevo_usuario(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario creado correctamente.')
            return redirect('lista_usuarios')
    else:
        form = RegistroUsuarioForm()
    
    return render(request, 'modulo_verificacion/form_generico.html', {
        'form': form,
        'titulo': 'Registrar Nuevo Usuario',
        'descripcion': 'Asigne un nombre, rol y credenciales para el nuevo acceso al software.'
    })


###### Sección para listar y desactivar elementos

# Seccion para equipos
@login_required
def lista_equipos(request):
    # Solo mostramos los que están activos (True)
    equipos = DireccionIP.objects.filter(estado=True).order_by('-id')
    print(equipos.values())
    return render(request, 'modulo_verificacion/lista_equipos.html', {'equipos': equipos})

@login_required
def desactivar_equipo(request, pk):
    if request.method == 'POST':
        equipo = get_object_or_404(DireccionIP, pk=pk)
        equipo.estado = False  # El "borrado" lógico
        equipo.save()
    return redirect('lista_equipos')


# Seccion para proyectos
@login_required
def lista_proyectos(request):
    # Obtenemos solo proyectos con estado=True
    proyectos = Proyecto.objects.filter(estado=True).order_by('nombre')
    return render(request, 'modulo_verificacion/lista_proyectos.html', {'proyectos': proyectos})

@login_required
def desactivar_proyecto(request, pk):
    if request.method == 'POST':
        proyecto = get_object_or_404(Proyecto, pk=pk)
        proyecto.estado = False
        proyecto.save()
        # Opcional: Podrías desactivar también todos los equipos asociados aquí
    return redirect('lista_proyectos')

# Seccion para sitios
@login_required
def lista_sitios(request):
    # Obtenemos los sitios activos, ordenados por los más recientes
    sitios = SitioWeb.objects.filter(estado=True).order_by('-fecha_registro')
    return render(request, 'modulo_verificacion/lista_sitios.html', {'sitios': sitios})

@login_required
def desactivar_sitio(request, pk):
    if request.method == 'POST':
        sitio = get_object_or_404(SitioWeb, pk=pk)
        sitio.estado = False  # Borrado lógico
        sitio.save()
    return redirect('lista_sitios')

# Seccion para Anuncios
@login_required
def lista_anuncios(request):
    # Mostramos anuncios activos, ordenados por la fecha del evento más próxima
    anuncios = Anuncio.objects.filter(estado=True).order_by('fecha_evento')
    print(anuncios.values())
    return render(request, 'modulo_verificacion/lista_anuncios.html', {'anuncios': anuncios})

@login_required
def desactivar_anuncio(request, pk):
    if request.method == 'POST':
        anuncio = get_object_or_404(Anuncio, pk=pk)
        anuncio.estado = False  # Borrado lógico
        anuncio.save()
    return redirect('lista_anuncios')

# Seccion para usuarios
@staff_member_required
def lista_usuarios(request):
    # Listamos todos los usuarios activos, excepto al que está logueado actualmente
    # (Para evitar que se desactive a sí mismo por error)
    usuarios = Usuario.objects.filter(estado=True)#.exclude(id=request.user.id).order_by('-date_joined')
    print(usuarios)
    return render(request, 'modulo_verificacion/lista_usuarios.html', {'usuarios': usuarios})

@staff_member_required
def desactivar_usuario(request, pk):
    if request.method == 'POST':
        usuario = get_object_or_404(Usuario, pk=pk)
        usuario.estado = False
        usuario.save()
    return redirect('lista_usuarios')

def view404(request, exception):
    return redirect('inicio')
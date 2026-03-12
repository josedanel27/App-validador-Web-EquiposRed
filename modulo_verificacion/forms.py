from django import forms
from .models import DireccionIP, Proyecto, Anuncio, SitioWeb, Usuario # Importas tu modelo
from django.contrib.auth.forms import UserCreationForm

# Formulario para registro de equipos
class EquipoRedForm(forms.ModelForm):
    class Meta:
        model = DireccionIP
        fields = ['nombre_equipo', 'ip_equipo', 'id_proyecto'] # Los campos que quieres mostrar
        
        # Opcional: Agregar clases de Tailwind para que se vea moderno
        widgets = {
            'nombre_equipo': forms.TextInput(attrs={'class': 'block w-full p-2 border rounded-lg focus:ring-blue-900'}),
            'ip_equipo': forms.TextInput(attrs={'class': 'block w-full p-2 border rounded-lg font-mono'}),
            'id_proyecto': forms.Select(attrs={'class': 'block w-full p-2 border rounded-lg'}),
        }

# Formulario para poyectos
class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = ['nombre'] # Ajusta el nombre exacto de tu campo en el modelo
        
        labels = {
            'nombre': 'Nombre del Nuevo Proyecto',
        }
        
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-900 focus:border-blue-900 outline-none transition',
                'placeholder': 'Ej. Sede Central, Sucursal Norte, etc.'
            }),
        }

# Formulario para agregar un anuncio
class AnuncioForm(forms.ModelForm):
    class Meta:
        model = Anuncio
        # Excluimos 'usuario' porque lo asignaremos en la vista
        fields = ['nombre', 'descripcion', 'fecha_evento']
        
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-900 outline-none',
                'placeholder': 'Ej. Mantenimiento Preventivo Core Piso 2'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-900 outline-none',
                'rows': 3,
                'placeholder': 'Detalla los equipos afectados...'
            }),
            'fecha_evento': forms.DateTimeInput(attrs={
                'class': 'block w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-900 outline-none',
                'type': 'datetime-local' # Esto activa el calendario nativo
            }),
        }

#Formulario para agregar sitios web
class SitioWebForm(forms.ModelForm):
    class Meta:
        model = SitioWeb
        fields = ['nombre_sitio', 'url_sitio', 'id_proyecto']
        
        widgets = {
            'nombre_sitio': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-900 outline-none',
                'placeholder': 'Ej. Portal de Clientes'
            }),
            'url_sitio': forms.URLInput(attrs={
                'class': 'block w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-900 outline-none font-mono text-sm',
                'placeholder': 'https://www.ejemplo.com'
            }),
            'id_proyecto': forms.Select(attrs={
                'class': 'block w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-900 outline-none'
            }),
        }

#Formulario para agregar nuevo usuario
class RegistroUsuarioForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Usuario
        # Incluimos los campos estándar de Django + tus campos personalizados
        fields = ("username", "nombre_completo", "email", "rol")
        
        widgets = {
            'username': forms.TextInput(attrs={'class': 'block w-full p-2 border rounded-lg focus:ring-blue-900'}),
            'nombre_completo': forms.TextInput(attrs={'class': 'block w-full p-2 border rounded-lg', 'placeholder': 'Ej. Juan Pérez'}),
            'email': forms.EmailInput(attrs={'class': 'block w-full p-2 border rounded-lg'}),
            'rol': forms.Select(attrs={'class': 'block w-full p-2 border rounded-lg'}),
        }
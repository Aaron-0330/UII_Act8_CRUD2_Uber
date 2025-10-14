from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario # Importamos tu modelo Usuario

# Listar usuarios
def index(request):
    usuarios = Usuario.objects.all() # Cambiamos Estudiante por Usuario
    return render(request, 'listar_usuarios.html', {'usuarios': usuarios}) # Cambiamos nombre del template y variable de contexto

# Ver usuario (detalle)
def ver_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id) # Cambiamos Estudiante por Usuario
    return render(request, 'ver_usuario.html', {'usuario': usuario}) # Cambiamos nombre del template y variable de contexto

# Agregar usuario
def agregar_usuario(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        email = request.POST['email'] # Nuevo campo
        telefono = request.POST.get('telefono', '') # Usar .get() para campos opcionales, con valor por defecto
        rol = request.POST['rol'] # Nuevo campo
        
        Usuario.objects.create(nombre=nombre, email=email, telefono=telefono, rol=rol) # Creamos un Usuario
        return redirect('lista_usuarios') # Redirigimos a la URL nombrada 'lista_usuarios'
    return render(request, 'agregar_usuario.html') # Cambiamos nombre del template

# Editar usuario
def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id) # Cambiamos Estudiante por Usuario
    if request.method == 'POST':
        usuario.nombre = request.POST['nombre']
        usuario.email = request.POST['email'] # Nuevo campo
        usuario.telefono = request.POST.get('telefono', '') # Usar .get() para campos opcionales
        usuario.rol = request.POST['rol'] # Nuevo campo
        usuario.save()
        return redirect('lista_usuarios') # Redirigimos a la URL nombrada 'lista_usuarios'
    return render(request, 'editar_usuario.html', {'usuario': usuario}) # Cambiamos nombre del template y variable de contexto

# Borrar usuario
def borrar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id) # Cambiamos Estudiante por Usuario
    if request.method == 'POST':
        usuario.delete()
        return redirect('lista_usuarios') # Redirigimos a la URL nombrada 'lista_usuarios'
    return render(request, 'borrar_usuario.html', {'usuario': usuario}) # Cambiamos nombre del template y variable de contexto
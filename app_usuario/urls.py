from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='lista_usuarios'),  # Muestra una lista de todos los usuarios
    path('<int:id>/', views.ver_usuario, name='ver_usuario'), # Para ver los detalles de un usuario específico
    path('agregar/', views.agregar_usuario, name='agregar_usuario'), # Para agregar un nuevo usuario
    path('editar/<int:id>/', views.editar_usuario, name='editar_usuario'), # Para editar un usuario existente
    path('borrar/<int:id>/', views.borrar_usuario, name='borrar_usuario'), # Para borrar un usuario
]
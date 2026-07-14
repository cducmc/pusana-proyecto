# Aquí van las rutas propias de esta app.
from django.urls import path
from . import views

app_name = 'probador'

urlpatterns = [
    # Esta ruta vacía corresponde a /probador/ y muestra la vista principal 
    # del maniquí interactivo
    path('', views.probador, name='probador'),
]

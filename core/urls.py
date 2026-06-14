from django.urls import path
from . import views

urlpatterns = [
    # Ruta principal del sitio
    path('', views.home, name='home'),
]

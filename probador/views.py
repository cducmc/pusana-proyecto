from django.http import HttpResponse

def probador(request):
    # Vista temporal de prueba - se reemplazará en el siguiente paso 
    # por la vista real que muestra el maniquí y las prendas disponibles
    return HttpResponse("Probador funcionando correctamente - paso 1 OK")

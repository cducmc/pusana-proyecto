# core/views.py
# Vistas de la aplicación core - Adaptado con el nombre correcto

from django.shortcuts import render
from django.templatetags.static import static

from .models import Benefit, FAQ, GalleryImage, KPI, Objective, SiteSettings, Testimonial


def home(request):
    """
    Vista principal de la página de inicio.
    
    Explicación del flujo:
    1. El usuario visita http://localhost:8000/
    2. Django busca en urls.py qué vista llamar
    3. Se ejecuta esta función home()
    4. La función prepara los datos en el diccionario 'contexto'
    5. render() toma la plantilla home.html y reemplaza las variables {{ }} con los datos
    6. Django devuelve el HTML final al navegador del usuario
    
    Args:
        request: Objeto HttpRequest que Django crea automáticamente
                 Contiene información sobre la petición (método, usuario, cookies, etc.)
    
    Returns:
        HttpResponse: HTML renderizado con los datos del contexto
    """
    
    site_settings = SiteSettings.objects.first()

    # Solo mostramos contenido activo y publicado.
    published_filter = {"activo": True, "estado": "publicado"}

    # Fallbacks: el sitio sigue funcionando aunque aún no haya datos en admin.
    kpis = list(KPI.objects.filter(**published_filter))
    if not kpis:
        kpis = [
            {"valor": 950, "sufijo": "+", "label": "Prendas recuperadas"},
            {"valor": 320, "sufijo": "+", "label": "Clientas felices"},
            {"valor": 78, "sufijo": "%", "label": "Ahorro promedio por compra"},
            {"valor": 4.9, "sufijo": "/5", "label": "Calificacion de experiencia"},
        ]

    objetivos_qs = list(Objective.objects.filter(**published_filter).values_list("texto", flat=True))
    if not objetivos_qs:
        objetivos_qs = [
            "Reducir el desperdicio textil",
            "Ofrecer moda accesible y de calidad",
            "Educar sobre consumo responsable",
            "Crear una comunidad sostenible",
            "Promover la economia circular",
        ]

    beneficios = list(Benefit.objects.filter(**published_filter))
    if not beneficios:
        beneficios = [
            {
                "icono": "fa-gem",
                "titulo": "Curaduria con criterio",
                "descripcion": "Seleccionamos piezas por estado, estilo y versatilidad para que compres con seguridad.",
            },
            {
                "icono": "fa-recycle",
                "titulo": "Impacto medible",
                "descripcion": "Cada compra reduce huella textil y prolonga el ciclo de vida de prendas valiosas.",
            },
            {
                # Usamos un icono de Font Awesome Free compatible con el CDN cargado.
                "icono": "fa-star",
                "titulo": "Estilo unico",
                "descripcion": "Looks irrepetibles que te diferencian sin comprometer tu presupuesto.",
            },
        ]

    imagenes_db = GalleryImage.objects.filter(**published_filter)
    imagenes_galeria = [
        {
            "url": imagen.imagen.url,
            "titulo": imagen.titulo,
            "descripcion": imagen.descripcion,
        }
        for imagen in imagenes_db
        if imagen.imagen
    ]
    if not imagenes_galeria:
        imagenes_galeria = [
            {
                "url": static("core/img/galeria/vintage-1.jpg"),
                "titulo": "Estilo Vintage",
                "descripcion": "Piezas unicas con historia",
            },
            {
                "url": static("core/img/galeria/sostenible-1.jpg"),
                "titulo": "Moda Sostenible",
                "descripcion": "Calidad que perdura en el tiempo",
            },
            {
                "url": static("core/img/galeria/estilo-1.jpg"),
                "titulo": "Estilo Unico",
                "descripcion": "Encuentra tu look perfecto",
            },
        ]

    testimonios = list(Testimonial.objects.filter(**published_filter).values("nombre", "ciudad", "texto"))
    if not testimonios:
        testimonios = [
            {
                "nombre": "Daniela R.",
                "ciudad": "Inirida",
                "texto": "Encontre prendas hermosas y de gran calidad. La asesoria fue impecable y super cercana.",
            },
            {
                "nombre": "Paola M.",
                "ciudad": "Guainia",
                "texto": "Me encanta que cada compra tenga proposito. Pusana logro que vista mejor y consuma mejor.",
            },
            {
                "nombre": "Andrea C.",
                "ciudad": "Inirida",
                "texto": "La experiencia se siente premium: orden, buen gusto y piezas que no ves en todas partes.",
            },
        ]

    faqs = list(FAQ.objects.filter(**published_filter).values("pregunta", "respuesta"))
    if not faqs:
        faqs = [
            {
                "pregunta": "Como se seleccionan las prendas?",
                "respuesta": "Cada prenda pasa por filtros de estado, limpieza, tendencia y versatilidad antes de exhibirse.",
            },
            {
                "pregunta": "Puedo reservar una prenda por WhatsApp?",
                "respuesta": "Si. Escribenos por WhatsApp y te ayudamos a reservar segun disponibilidad diaria.",
            },
            {
                "pregunta": "Reciben prendas para segunda oportunidad?",
                "respuesta": "Si. Evaluamos prendas en excelente estado para mantener el estandar de la tienda.",
            },
        ]

    # CONTEXTO: ahora viene desde base de datos (admin) con valores por defecto.
    contexto = {
        "titulo_pagina": "Inicio",
        "nombre_negocio": site_settings.nombre_negocio if site_settings else "Pusana",
        "slogan": site_settings.slogan if site_settings else "Renueva tu estilo, cuida el planeta",
        "descripcion_corta": (
            site_settings.descripcion_corta
            if site_settings
            else "Moda circular premium para mujeres que quieren vestir con identidad y consciencia."
        ),
        "mision": (
            site_settings.mision
            if site_settings and site_settings.mision
            else "Promover la moda sostenible y circular, ofreciendo ropa de segunda mano de calidad que reduce el impacto ambiental y democratiza el acceso a la moda."
        ),
        "vision": (
            site_settings.vision
            if site_settings and site_settings.vision
            else "Ser el referente en moda circular de la region, creando una comunidad consciente que valora la sostenibilidad y el estilo unico."
        ),
        "objetivos": objetivos_qs,
        "kpis": kpis,
        "beneficios": beneficios,
        "direccion": site_settings.direccion if site_settings and site_settings.direccion else "Calle 20 # 8-62, barrio Berlin, Inirida, Guainia",
        "telefono": site_settings.telefono if site_settings and site_settings.telefono else "+573112764418",
        "telefono_mostrar": (
            site_settings.telefono_mostrar if site_settings and site_settings.telefono_mostrar else "+57 311 2764418"
        ),
        "email": site_settings.email if site_settings and site_settings.email else "tutiendapusana@gmail.com",
        "horario": site_settings.horario if site_settings and site_settings.horario else "Lunes a Sabado: 8:00 AM - 6:00 PM",
        "imagenes_galeria": imagenes_galeria,
        "redes_sociales": {
            "facebook": (
                site_settings.facebook
                if site_settings and site_settings.facebook
                else "https://www.facebook.com/profile.php?id=61585435016999"
            ),
            "instagram": (
                site_settings.instagram
                if site_settings and site_settings.instagram
                else "https://www.instagram.com/tutiendapusana/"
            ),
            "whatsapp": (
                site_settings.whatsapp
                if site_settings and site_settings.whatsapp
                else "https://wa.me/573112764418?text=Hola,%20vengo%20desde%20la%20pagina%20web%20de%20Pusana"
            ),
        },
        "testimonios": testimonios,
        "faqs": faqs,
    }
    
    # render() combina la plantilla con el contexto y devuelve HTML
    # Sintaxis: render(request, 'ruta/plantilla.html', diccionario_contexto)
    return render(request, 'core/home.html', contexto)


def nosotros(request):
    """
    Vista para una página dedicada a "Nosotros".
    
    Esta vista está preparada para cuando crees una página separada
    con más información sobre la empresa.
    
    Args:
        request: Objeto HttpRequest de Django
    
    Returns:
        HttpResponse: HTML renderizado
    """
    contexto = {
        'titulo_pagina': 'Nosotros',
        'nombre_negocio': 'Pusana'
    }
    # ✅ IMPORTANTE: Siempre pasa el contexto como tercer parámetro
    return render(request, 'core/nosotros.html', contexto)


def contacto(request):
    """
    Vista para página de contacto con formulario.
    
    Aquí podrás procesar formularios cuando los implementes.
    Por ahora solo muestra la página.
    
    Args:
        request: Objeto HttpRequest de Django
    
    Returns:
        HttpResponse: HTML renderizado
    """
    contexto = {
        'titulo_pagina': 'Contacto',
        'nombre_negocio': 'Pusana',
        'direccion': 'Calle 20 # 8-62, barrio Berlin, Inirida, Guainía',
        'telefono': '+573112764418',
        'telefono_mostrar': '+57 311 2764418',
        'email': 'Tutiendapusana@gmail.com',
    }
    # ✅ IMPORTANTE: Siempre pasa el contexto como tercer parámetro
    return render(request, 'core/contacto.html', contexto)
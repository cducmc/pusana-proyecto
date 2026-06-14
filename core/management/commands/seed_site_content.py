from django.core.management.base import BaseCommand
from django.db import transaction

from core.models import Benefit, FAQ, KPI, Objective, SiteSettings, Testimonial


class Command(BaseCommand):
    help = "Crea o actualiza contenido inicial del sitio para trabajar desde admin"

    @transaction.atomic
    def handle(self, *args, **options):
        # 1) Configuracion global unica del sitio
        settings_obj, created = SiteSettings.objects.get_or_create(
            id=1,
            defaults={
                "nombre_negocio": "Pusana",
                "slogan": "Renueva tu estilo, cuida el planeta",
                "descripcion_corta": "Curaduria de moda circular premium para mujeres que quieren vestir con identidad y consciencia.",
                "mision": "Promover la moda sostenible y circular, ofreciendo ropa de segunda mano de calidad que reduce el impacto ambiental.",
                "vision": "Ser el referente en moda circular de la region, creando una comunidad consciente.",
                "direccion": "Calle 20 # 8-62, barrio Berlin, Inirida, Guainia",
                "telefono": "+573112764418",
                "telefono_mostrar": "+57 311 2764418",
                "email": "tutiendapusana@gmail.com",
                "horario": "Lunes a Sabado: 8:00 AM - 6:00 PM",
                "facebook": "https://www.facebook.com/profile.php?id=61585435016999",
                "instagram": "https://www.instagram.com/tutiendapusana/",
                "whatsapp": "https://wa.me/573112764418?text=Hola,%20vengo%20desde%20la%20pagina%20web%20de%20Pusana",
            },
        )
        if created:
            self.stdout.write(self.style.SUCCESS("SiteSettings creado"))
        else:
            self.stdout.write(self.style.WARNING("SiteSettings ya existia, no se sobreescribio"))

        # 2) KPIs iniciales
        kpis_data = [
            ("Prendas recuperadas", 950, "+", 1),
            ("Clientas felices", 320, "+", 2),
            ("Ahorro promedio por compra", 78, "%", 3),
            ("Calificacion de experiencia", 4.9, "/5", 4),
        ]
        for label, valor, sufijo, orden in kpis_data:
            KPI.objects.get_or_create(
                label=label,
                defaults={
                    "valor": valor,
                    "sufijo": sufijo,
                    "orden": orden,
                    "activo": True,
                    "estado": "publicado",
                },
            )

        # 3) Objetivos
        objetivos_data = [
            "Reducir el desperdicio textil",
            "Ofrecer moda accesible y de calidad",
            "Educar sobre consumo responsable",
            "Crear una comunidad sostenible",
            "Promover la economia circular",
        ]
        for idx, texto in enumerate(objetivos_data, start=1):
            Objective.objects.get_or_create(
                texto=texto,
                defaults={"orden": idx, "activo": True, "estado": "publicado"},
            )

        # 4) Beneficios
        beneficios_data = [
            (
                "fa-gem",
                "Curaduria con criterio",
                "Seleccionamos piezas por estado, estilo y versatilidad para que compres con seguridad.",
                1,
            ),
            (
                "fa-recycle",
                "Impacto medible",
                "Cada compra reduce huella textil y prolonga el ciclo de vida de prendas valiosas.",
                2,
            ),
            (
                # fa-star funciona de forma consistente con Font Awesome Free.
                "fa-star",
                "Estilo unico",
                "Looks irrepetibles que te diferencian sin comprometer tu presupuesto.",
                3,
            ),
        ]
        for icono, titulo, descripcion, orden in beneficios_data:
            Benefit.objects.get_or_create(
                titulo=titulo,
                defaults={
                    "icono": icono,
                    "descripcion": descripcion,
                    "orden": orden,
                    "activo": True,
                    "estado": "publicado",
                },
            )

        # 5) Testimonios
        testimonios_data = [
            ("Daniela R.", "Inirida", "Encontre prendas hermosas y de gran calidad. La asesoria fue impecable y super cercana.", 1),
            ("Paola M.", "Guainia", "Me encanta que cada compra tenga proposito. Pusana logro que vista mejor y consuma mejor.", 2),
            ("Andrea C.", "Inirida", "La experiencia se siente premium: orden, buen gusto y piezas que no ves en todas partes.", 3),
        ]
        for nombre, ciudad, texto, orden in testimonios_data:
            Testimonial.objects.get_or_create(
                nombre=nombre,
                defaults={
                    "ciudad": ciudad,
                    "texto": texto,
                    "orden": orden,
                    "activo": True,
                    "estado": "publicado",
                },
            )

        # 6) FAQs
        faqs_data = [
            ("Como se seleccionan las prendas?", "Cada prenda pasa por filtros de estado, limpieza, tendencia y versatilidad antes de exhibirse.", 1),
            ("Puedo reservar una prenda por WhatsApp?", "Si. Escribenos por WhatsApp y te ayudamos a reservar segun disponibilidad diaria.", 2),
            ("Reciben prendas para segunda oportunidad?", "Si. Evaluamos prendas en excelente estado para mantener el estandar de la tienda.", 3),
        ]
        for pregunta, respuesta, orden in faqs_data:
            FAQ.objects.get_or_create(
                pregunta=pregunta,
                defaults={
                    "respuesta": respuesta,
                    "orden": orden,
                    "activo": True,
                    "estado": "publicado",
                },
            )

        self.stdout.write(self.style.SUCCESS("Contenido inicial cargado correctamente."))

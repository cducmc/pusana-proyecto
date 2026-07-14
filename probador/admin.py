from django.contrib import admin
from django.utils.html import format_html
from django.core.files.base import ContentFile
from io import BytesIO
from PIL import Image
from rembg import remove

from .models import Prenda


@admin.register(Prenda)
class PrendaAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Prenda.
    Permite gestionar el catálogo de prendas del probador virtual, 
    incluyendo una acción masiva para generar automáticamente la versión 
    con fondo transparente (imagen_overlay) a partir de la foto normal 
    (imagen_catalogo).
    """

    list_display = ('nombre', 'categoria', 'estado', 'orden', 'preview_catalogo', 'tiene_overlay')
    list_editable = ('estado', 'orden')
    list_filter = ('categoria', 'estado')
    search_fields = ('nombre',)
    actions = ['generar_overlay_sin_fondo']

    def preview_catalogo(self, obj):
        # Muestra una miniatura de la foto de catálogo directamente en la 
        # lista del admin, para identificar visualmente cada prenda sin 
        # tener que abrir el detalle
        if obj.imagen_catalogo:
            return format_html(
                '<img src="{}" style="height: 50px; border-radius: 4px;" />',
                obj.imagen_catalogo.url
            )
        return '(sin imagen)'
    preview_catalogo.short_description = 'Vista previa'

    def tiene_overlay(self, obj):
        # Indica de un vistazo si esta prenda ya tiene su versión sin 
        # fondo generada, o si todavía falta procesarla
        return bool(obj.imagen_overlay)
    tiene_overlay.short_description = 'Overlay generado'
    tiene_overlay.boolean = True  # Django lo muestra como ícono check/x

    def generar_overlay_sin_fondo(self, request, queryset):
        """
        Acción masiva del admin: toma la imagen_catalogo de cada prenda 
        seleccionada, le quita el fondo usando la librería rembg, y guarda 
        el resultado como PNG transparente en imagen_overlay.
        """
        procesadas = 0
        errores = 0

        for prenda in queryset:
            if not prenda.imagen_catalogo:
                errores += 1
                continue

            try:
                imagen_original = Image.open(prenda.imagen_catalogo.path)
                resultado_sin_fondo = remove(imagen_original)

                buffer = BytesIO()
                resultado_sin_fondo.save(buffer, format='PNG')

                nombre_archivo = f'{prenda.nombre.replace(" ", "_")}_overlay.png'
                prenda.imagen_overlay.save(
                    nombre_archivo,
                    ContentFile(buffer.getvalue()),
                    save=True
                )
                procesadas += 1
            except Exception as error:
                errores += 1
                self.message_user(
                    request,
                    f'Error procesando "{prenda.nombre}": {error}',
                    level='ERROR'
                )

        if procesadas:
            self.message_user(request, f'{procesadas} prenda(s) procesadas correctamente.')
        if errores:
            self.message_user(request, f'{errores} prenda(s) tuvieron errores.', level='WARNING')

    generar_overlay_sin_fondo.short_description = 'Quitar fondo y generar overlay'

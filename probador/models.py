from django.db import models
from core.models import PublishableModel
from core.validators import validate_image_extension, validate_image_size


class Prenda(PublishableModel):
    """
    Prenda del catálogo que puede colocarse sobre el maniquí virtual del 
    probador. Hereda el flujo borrador/publicado de PublishableModel 
    (definido en core.models), manteniendo consistencia con el resto del 
    contenido editable del sitio.
    """

    CATEGORIA_CHOICES = [
        ('superior', 'Parte superior'),
        ('inferior', 'Parte inferior'),
        ('vestido', 'Vestido / prenda completa'),
        ('calzado', 'Calzado'),
        ('accesorio', 'Accesorio'),
    ]

    nombre = models.CharField(
        max_length=100,
        help_text='Nombre descriptivo de la prenda, ej: "Camisa denim azul"'
    )

    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIA_CHOICES,
        db_index=True,  # Se filtra por categoría en cada carga del probador,
                          # el índice acelera esa consulta
        help_text='Define en qué capa del maniquí se coloca esta prenda'
    )

    imagen_catalogo = models.ImageField(
        upload_to='probador/catalogo/',
        validators=[validate_image_extension, validate_image_size],
        help_text='Foto normal de la prenda, misma calidad que el catálogo general'
    )

    imagen_overlay = models.ImageField(
        upload_to='probador/overlays/',
        validators=[validate_image_extension, validate_image_size],
        blank=True,
        null=True,
        help_text='Versión recortada con fondo transparente (PNG), generada '
                   'desde el admin con la acción "Quitar fondo y generar overlay"'
    )

    orden = models.PositiveIntegerField(
        default=0,
        help_text='Orden manual de aparición dentro de su categoría'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['categoria', 'orden']
        verbose_name = 'Prenda'
        verbose_name_plural = 'Prendas'

    def __str__(self):
        return f'{self.nombre} ({self.get_categoria_display()})'

import os
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


def validate_image_upload(value):
    valid_extensions = ["jpg", "jpeg", "png", "webp"]
    extension = os.path.splitext(value.name)[1].lstrip(".").lower()
    if extension not in valid_extensions:
        raise ValidationError(
            "Formato no válido. Solo se permiten imágenes JPG, JPEG, PNG o WEBP."
        )

    max_size = 5 * 1024 * 1024
    if value.size > max_size:
        raise ValidationError("Tamaño máximo permitido: 5 MB.")


class SiteSettings(models.Model):
	"""Configuracion global editable del sitio."""

	nombre_negocio = models.CharField(max_length=120, default="Pusana")
	slogan = models.CharField(max_length=180, default="Renueva tu estilo, cuida el planeta")
	descripcion_corta = models.TextField(
		default="Curaduria de moda circular premium para mujeres que quieren vestir con identidad y consciencia."
	)

	mision = models.TextField(blank=True)
	vision = models.TextField(blank=True)

	direccion = models.CharField(max_length=220, blank=True)
	telefono = models.CharField(max_length=30, blank=True)
	telefono_mostrar = models.CharField(max_length=30, blank=True)
	email = models.EmailField(blank=True)
	horario = models.CharField(max_length=120, blank=True)

	facebook = models.URLField(blank=True)
	instagram = models.URLField(blank=True)
	whatsapp = models.URLField(blank=True)

	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		verbose_name = "Configuracion del sitio"
		verbose_name_plural = "Configuracion del sitio"

	def __str__(self):
		return "Configuracion principal"


class PublishableModel(models.Model):
	"""Base reutilizable para flujo editorial: borrador/publicado."""

	class Estado(models.TextChoices):
		BORRADOR = "borrador", "Borrador"
		PUBLICADO = "publicado", "Publicado"

	estado = models.CharField(max_length=12, choices=Estado.choices, default=Estado.BORRADOR)
	publicado_en = models.DateTimeField(blank=True, null=True)

	class Meta:
		abstract = True

	def save(self, *args, **kwargs):
		# Si pasa a publicado y no tiene fecha, la registramos automaticamente.
		if self.estado == self.Estado.PUBLICADO and not self.publicado_en:
			self.publicado_en = timezone.now()
		super().save(*args, **kwargs)


class KPI(PublishableModel):
	"""Indicadores numericos que aparecen en la banda de metricas."""

	label = models.CharField(max_length=100)
	valor = models.DecimalField(max_digits=8, decimal_places=1)
	sufijo = models.CharField(max_length=10, default="+")
	orden = models.PositiveIntegerField(default=0)
	activo = models.BooleanField(default=True)

	class Meta:
		ordering = ["orden", "id"]

	def __str__(self):
		return self.label


class Objective(PublishableModel):
	"""Objetivos de negocio mostrados en la tarjeta de objetivos."""

	texto = models.CharField(max_length=180)
	orden = models.PositiveIntegerField(default=0)
	activo = models.BooleanField(default=True)

	class Meta:
		ordering = ["orden", "id"]

	def __str__(self):
		return self.texto


class Benefit(PublishableModel):
	"""Beneficios diferenciales del negocio."""

	icono = models.CharField(
		max_length=40,
		default="fa-star",
		help_text="Clase de Font Awesome, por ejemplo: fa-gem",
	)
	titulo = models.CharField(max_length=100)
	descripcion = models.TextField()
	orden = models.PositiveIntegerField(default=0)
	activo = models.BooleanField(default=True)

	class Meta:
		ordering = ["orden", "id"]

	def __str__(self):
		return self.titulo


class GalleryImage(PublishableModel):
	"""Imagenes administrables del carrusel principal."""

	titulo = models.CharField(max_length=120)
	descripcion = models.CharField(max_length=220, blank=True)
	imagen = models.ImageField(
		upload_to="galeria/",
		validators=[
			FileExtensionValidator(
				allowed_extensions=["jpg", "jpeg", "png", "webp"],
				message="Formato no válido. Solo se permiten JPG, JPEG, PNG o WEBP.",
			),
			validate_image_upload,
		],
		help_text="Formatos permitidos: JPG, JPEG, PNG, WEBP. Tamaño máximo: 5 MB.",
	)
	orden = models.PositiveIntegerField(default=0)
	activo = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["orden", "id"]

	def __str__(self):
		return self.titulo


class Testimonial(PublishableModel):
	"""Testimonios de clientas."""

	nombre = models.CharField(max_length=100)
	ciudad = models.CharField(max_length=80, blank=True)
	texto = models.TextField()
	orden = models.PositiveIntegerField(default=0)
	activo = models.BooleanField(default=True)

	class Meta:
		ordering = ["orden", "id"]

	def __str__(self):
		return f"{self.nombre} ({self.ciudad})"


class FAQ(PublishableModel):
	"""Preguntas frecuentes publicadas en el home."""

	pregunta = models.CharField(max_length=180)
	respuesta = models.TextField()
	orden = models.PositiveIntegerField(default=0)
	activo = models.BooleanField(default=True)

	class Meta:
		verbose_name = "FAQ"
		verbose_name_plural = "FAQs"
		ordering = ["orden", "id"]

	def __str__(self):
		return self.pregunta

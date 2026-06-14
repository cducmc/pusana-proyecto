from django.contrib import admin
from django.utils.html import format_html

from .models import Benefit, FAQ, GalleryImage, KPI, Objective, SiteSettings, Testimonial


# Personalizamos los textos del admin para que el panel se sienta mas claro.
admin.site.site_header = "Panel administrativo Pusana"
admin.site.site_title = "Admin Pusana"
admin.site.index_title = "Gestion del contenido del sitio"


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
	"""Deja una sola configuracion global editable desde admin."""

	list_display = ("nombre_negocio", "telefono_mostrar", "email", "updated_at")
	readonly_fields = ("updated_at",)

	# Agrupamos campos por seccion para que sea obvio que editar.
	fieldsets = (
		(
			"Marca",
			{
				"fields": ("nombre_negocio", "slogan", "descripcion_corta"),
				"description": "Aqui editas la informacion principal visible en el home.",
			},
		),
		(
			"Identidad de la marca",
			{
				"fields": ("mision", "vision"),
				"description": "Desde aqui cambias la seccion de mision y vision de la pagina.",
			},
		),
		(
			"Contacto",
			{
				"fields": ("direccion", "telefono", "telefono_mostrar", "email", "horario"),
			},
		),
		(
			"Redes sociales",
			{
				"fields": ("facebook", "instagram", "whatsapp"),
			},
		),
		(
			"Control",
			{
				"fields": ("updated_at",),
			},
		),
	)

	def has_add_permission(self, request):
		# Evita crear multiples configuraciones globales.
		if SiteSettings.objects.exists():
			return False
		return super().has_add_permission(request)


@admin.register(KPI)
class KPIAdmin(admin.ModelAdmin):
	list_display = ("label", "valor", "sufijo", "estado", "orden", "activo")
	list_editable = ("estado", "orden", "activo")
	list_filter = ("estado", "activo")
	search_fields = ("label",)


@admin.register(Objective)
class ObjectiveAdmin(admin.ModelAdmin):
	list_display = ("texto", "estado", "orden", "activo")
	list_editable = ("estado", "orden", "activo")
	list_filter = ("estado", "activo")
	search_fields = ("texto",)


@admin.register(Benefit)
class BenefitAdmin(admin.ModelAdmin):
	list_display = ("titulo", "icono", "estado", "orden", "activo")
	list_editable = ("estado", "orden", "activo")
	list_filter = ("estado", "activo")
	search_fields = ("titulo", "descripcion", "icono")


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
	list_display = ("titulo", "estado", "orden", "activo", "preview")
	list_editable = ("estado", "orden", "activo")
	list_filter = ("estado", "activo")
	search_fields = ("titulo", "descripcion")

	def preview(self, obj):
		if not obj.imagen:
			return "-"
		return format_html('<img src="{}" style="height: 42px; border-radius: 6px;" />', obj.imagen.url)

	preview.short_description = "Vista previa"


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
	list_display = ("nombre", "ciudad", "estado", "orden", "activo")
	list_editable = ("estado", "orden", "activo")
	list_filter = ("estado", "activo")
	search_fields = ("nombre", "ciudad", "texto")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
	list_display = ("pregunta", "estado", "orden", "activo")
	list_editable = ("estado", "orden", "activo")
	list_filter = ("estado", "activo")
	search_fields = ("pregunta", "respuesta")

from django.contrib import admin
from .models import RegistroLoteria


@admin.register(RegistroLoteria)
class RegistroLoteriaAdmin(admin.ModelAdmin):
    """Configuración del panel de administración para RegistroLoteria."""

    list_display = ('numero', 'fecha', 'creado_por', 'creado_en', 'modificado_por', 'modificado_en')
    list_filter = ('fecha', 'creado_por', 'modificado_por')
    search_fields = ('numero',)
    readonly_fields = ('creado_por', 'creado_en', 'modificado_por', 'modificado_en')
    ordering = ('-creado_en',)

    def save_model(self, request, obj, form, change):
        """Asignar automáticamente el usuario de auditoría desde el admin."""
        if not change:
            # Creación → asignar creado_por
            obj.creado_por = request.user
        else:
            # Edición → asignar modificado_por y modificado_en
            from django.utils import timezone
            obj.modificado_por = request.user
            obj.modificado_en = timezone.now()
        super().save_model(request, obj, form, change)

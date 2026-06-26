from django.db import models
from django.conf import settings


class RegistroLoteria(models.Model):
    """
    Modelo que representa un registro de número de lotería.
    Cada instancia = una fila en la tabla 'loteria_registroloteria'.

    Campos según CU-LOT-001 y CU-LOT-002:
      - numero:         Número de lotería (entero positivo > 0)
      - fecha:          Fecha del sorteo
      - creado_por:     Usuario que realizó el registro        (auditoría creación)
      - creado_en:      Fecha/hora automática de creación      (auditoría creación)
      - modificado_por: Usuario que realizó la última edición  (auditoría actualización)
      - modificado_en:  Fecha/hora de la última modificación   (auditoría actualización)
    """

    # --- Campos del formulario ---
    numero = models.PositiveIntegerField(
        verbose_name="Número de Lotería",
        help_text="Ingrese un número entero positivo mayor a cero."
    )

    fecha = models.DateField(
        verbose_name="Fecha del Sorteo",
        help_text="Seleccione la fecha del sorteo."
    )

    # --- Campos de auditoría: creación (CU-LOT-001 / RN-005) ---
    creado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='registros_creados',
        verbose_name="Registrado por",
        help_text="Usuario que realizó el registro."
    )

    creado_en = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de Creación",
        help_text="Fecha y hora en que se creó el registro."
    )

    # --- Campos de auditoría: actualización (CU-LOT-002 / RN-005) ---
    modificado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='registros_modificados',
        verbose_name="Modificado por",
        help_text="Usuario que realizó la última modificación."
    )

    modificado_en = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Fecha de Modificación",
        help_text="Fecha y hora de la última modificación."
    )

    class Meta:
        # RN-003: No se permite registrar el mismo número para la misma fecha
        constraints = [
            models.UniqueConstraint(
                fields=['numero', 'fecha'],
                name='unique_numero_fecha',
                violation_error_message="Ya existe un registro con este número para la misma fecha de sorteo."
            )
        ]
        verbose_name = "Registro de Lotería"
        verbose_name_plural = "Registros de Lotería"
        ordering = ['-creado_en']

    def __str__(self):
        return f"Número {self.numero} — {self.fecha}"

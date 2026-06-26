from django import forms
from .models import RegistroLoteria


class RegistroLoteriaForm(forms.ModelForm):
    """
    Formulario basado en el modelo RegistroLoteria.
    Se usa tanto para CREAR (CU-LOT-001) como para ACTUALIZAR (CU-LOT-002).

    Validaciones implementadas:
      - FA-1: Campos obligatorios vacíos  → error de campo requerido (Django lo hace por defecto)
      - FA-2: Número duplicado para la misma fecha → validación personalizada en clean()
      - RN-002: Número debe ser entero positivo mayor a cero
      - RN-003: Al editar, excluye el registro actual de la verificación de duplicados
    """

    class Meta:
        model = RegistroLoteria
        # Solo los campos que el usuario llena; los de auditoría se asignan en la vista
        fields = ['numero', 'fecha']

        widgets = {
            'numero': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 4521',
                'min': '1',
                'id': 'id_numero',
            }),
            'fecha': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'id': 'id_fecha',
            }),
        }

    def clean_numero(self):
        """RN-002: El número debe ser un entero positivo mayor a cero."""
        numero = self.cleaned_data.get('numero')
        if numero is not None and numero <= 0:
            raise forms.ValidationError("El número de lotería debe ser mayor a cero.")
        return numero

    def clean(self):
        """
        FA-2 / RN-003: No se permite duplicados (mismo número + misma fecha).
        Al editar (self.instance.pk existe), se excluye el registro actual
        de la verificación para permitir guardar sin cambiar esos campos.
        Corresponde a: existeDuplicado(numero, fecha, excludeId=id) del DS.
        """
        cleaned_data = super().clean()
        numero = cleaned_data.get('numero')
        fecha = cleaned_data.get('fecha')

        if numero and fecha:
            queryset = RegistroLoteria.objects.filter(
                numero=numero,
                fecha=fecha
            )
            # Si estamos editando, excluir el registro actual (excludeId=id)
            if self.instance.pk:
                queryset = queryset.exclude(pk=self.instance.pk)

            if queryset.exists():
                raise forms.ValidationError(
                    "Ya existe ese número registrado para esa fecha de sorteo."
                )

        return cleaned_data

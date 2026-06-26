from django.test import TestCase
from loteria.forms import RegistroLoteriaForm
from loteria.models import RegistroLoteria
from datetime import date


class RegistroLoteriaFormValidoTest(TestCase):
    """
    Tests del formulario — datos válidos y validación de campos.
    Cubre: CP-REG-008 a CP-REG-014.
    """

    def test_formulario_valido(self):
        """CP-REG-008: Formulario válido con datos correctos."""
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos)
        self.assertTrue(form.is_valid())

    def test_numero_vacio(self):
        """CP-REG-009 / FA-1: Número vacío genera error de validación."""
        datos = {'numero': '', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)

    def test_fecha_vacia(self):
        """CP-REG-010 / FA-1: Fecha vacía genera error de validación."""
        datos = {'numero': '4521', 'fecha': ''}
        form = RegistroLoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('fecha', form.errors)

    def test_ambos_campos_vacios(self):
        """CP-REG-011 / FA-1: Ambos campos vacíos genera errores."""
        datos = {'numero': '', 'fecha': ''}
        form = RegistroLoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)
        self.assertIn('fecha', form.errors)

    def test_numero_cero(self):
        """CP-REG-012 / RN-002: Número cero genera error (borde)."""
        datos = {'numero': '0', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)

    def test_numero_negativo(self):
        """CP-REG-013 / RN-002: Número negativo genera error."""
        datos = {'numero': '-5', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)

    def test_numero_minimo_valido(self):
        """CP-REG-014 / RN-002: Número mínimo válido (1) es aceptado (borde)."""
        datos = {'numero': '1', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos)
        self.assertTrue(form.is_valid())

    def test_fecha_formato_invalido(self):
        """Fecha con formato incorrecto debe producir error."""
        datos = {'numero': '4521', 'fecha': 'no-es-fecha'}
        form = RegistroLoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('fecha', form.errors)

    def test_formulario_solo_tiene_dos_campos(self):
        """El formulario solo expone los campos 'numero' y 'fecha'."""
        form = RegistroLoteriaForm()
        self.assertEqual(list(form.fields.keys()), ['numero', 'fecha'])


class RegistroLoteriaFormDuplicadoCrearTest(TestCase):
    """
    Tests de validación de duplicados al CREAR (CU-LOT-001).
    Cubre: CP-REG-015.
    """

    def setUp(self):
        """Crear un registro existente para verificar duplicados."""
        self.registro_existente = RegistroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_duplicado_detectado_al_crear(self):
        """CP-REG-015 / FA-2: Duplicado al crear muestra error en non_field_errors."""
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertTrue(len(form.non_field_errors()) > 0)

    def test_sin_duplicado_diferente_fecha(self):
        """Mismo número con fecha diferente no es duplicado."""
        datos = {'numero': '4521', 'fecha': '2025-07-20'}
        form = RegistroLoteriaForm(data=datos)
        self.assertTrue(form.is_valid())

    def test_sin_duplicado_diferente_numero(self):
        """Número diferente con misma fecha no es duplicado."""
        datos = {'numero': '9999', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos)
        self.assertTrue(form.is_valid())


class RegistroLoteriaFormDuplicadoEditarTest(TestCase):
    """
    Tests de validación de duplicados al EDITAR (CU-LOT-002).
    Cubre: CP-ACT-011, CP-ACT-012.
    """

    def setUp(self):
        self.registro1 = RegistroLoteria.objects.create(
            numero=4521, fecha=date(2025, 6, 15)
        )
        self.registro2 = RegistroLoteria.objects.create(
            numero=9999, fecha=date(2025, 7, 20)
        )

    def test_editar_mismo_registro_no_es_duplicado(self):
        """CP-ACT-011 / RN-003: Editar sin cambiar datos no genera duplicado (excludeId)."""
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos, instance=self.registro1)
        self.assertTrue(form.is_valid())

    def test_editar_genera_duplicado_con_otro_registro(self):
        """CP-ACT-012 / FA-2: Editar generando duplicado con otro registro da error."""
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = RegistroLoteriaForm(data=datos, instance=self.registro2)
        self.assertFalse(form.is_valid())
        self.assertTrue(len(form.non_field_errors()) > 0)

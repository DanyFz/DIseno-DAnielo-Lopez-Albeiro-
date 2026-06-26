from django.test import TestCase
from django.contrib.auth.models import User
from loteria.models import RegistroLoteria
from datetime import date


class RegistroLoteriaCreacionTest(TestCase):
    """
    Tests del modelo RegistroLoteria — Creación, lectura, __str__ y auditoría.
    Cubre: CP-REG-001 a CP-REG-004.
    """

    def test_crear_registro(self):
        """CP-REG-001: Crear registro con datos válidos."""
        registro = RegistroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )
        self.assertEqual(registro.numero, 4521)
        self.assertEqual(registro.fecha, date(2025, 6, 15))

    def test_str_retorna_formato_correcto(self):
        """CP-REG-002: El método __str__ retorna 'Número X — YYYY-MM-DD'."""
        registro = RegistroLoteria(numero=7777, fecha=date(2025, 12, 31))
        self.assertEqual(str(registro), "Número 7777 — 2025-12-31")

    def test_creado_en_se_asigna_automaticamente(self):
        """CP-REG-003 / RN-005: El campo creado_en se asigna automáticamente al crear."""
        registro = RegistroLoteria.objects.create(
            numero=1234,
            fecha=date(2025, 1, 1)
        )
        self.assertIsNotNone(registro.creado_en)

    def test_creado_por_con_usuario(self):
        """CP-REG-004 / RN-005: El campo creado_por puede asignarse a un usuario."""
        usuario = User.objects.create_user('admin_test', password='pass123')
        registro = RegistroLoteria.objects.create(
            numero=9999,
            fecha=date(2025, 6, 1),
            creado_por=usuario
        )
        self.assertEqual(registro.creado_por, usuario)

    def test_modificado_en_es_none_al_crear(self):
        """Verificar que modificado_en es None al crear un registro nuevo."""
        registro = RegistroLoteria.objects.create(
            numero=5555,
            fecha=date(2025, 3, 10)
        )
        self.assertIsNone(registro.modificado_en)

    def test_modificado_por_es_none_al_crear(self):
        """Verificar que modificado_por es None al crear un registro nuevo."""
        registro = RegistroLoteria.objects.create(
            numero=6666,
            fecha=date(2025, 4, 20)
        )
        self.assertIsNone(registro.modificado_por)


class RegistroLoteriaSetUpTest(TestCase):
    """
    Tests usando setUp para datos reutilizables.
    Verifica persistencia, lectura y actualización del modelo.
    """

    def setUp(self):
        """Datos de prueba reutilizables."""
        self.usuario = User.objects.create_user('admin_test', password='pass123')
        self.registro = RegistroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15),
            creado_por=self.usuario
        )

    def test_numero_correcto(self):
        self.assertEqual(self.registro.numero, 4521)

    def test_fecha_correcta(self):
        self.assertEqual(self.registro.fecha, date(2025, 6, 15))

    def test_creado_por_correcto(self):
        self.assertEqual(self.registro.creado_por.username, 'admin_test')

    def test_actualizar_numero(self):
        """Verificar que se puede actualizar el número del registro."""
        self.registro.numero = 9999
        self.registro.save()
        registro_actualizado = RegistroLoteria.objects.get(pk=self.registro.pk)
        self.assertEqual(registro_actualizado.numero, 9999)

    def test_actualizar_fecha(self):
        """Verificar que se puede actualizar la fecha del registro."""
        self.registro.fecha = date(2025, 12, 25)
        self.registro.save()
        self.assertEqual(
            RegistroLoteria.objects.get(pk=self.registro.pk).fecha,
            date(2025, 12, 25)
        )

    def test_persistencia_en_base_de_datos(self):
        """Verifica que el objeto fue guardado en la base de datos."""
        self.assertEqual(RegistroLoteria.objects.count(), 1)
        self.assertEqual(RegistroLoteria.objects.first().numero, 4521)


class RegistroLoteriaConstraintsTest(TestCase):
    """
    Tests para la restricción UniqueConstraint y metadatos del modelo.
    Cubre: CP-REG-005, CP-REG-006, CP-REG-007, RN-003.
    """

    def setUp(self):
        self.registro = RegistroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_duplicado_mismo_numero_misma_fecha_falla(self):
        """CP-REG-005 / RN-003: No se puede registrar el mismo número para la misma fecha."""
        from django.db import IntegrityError
        with self.assertRaises(IntegrityError):
            RegistroLoteria.objects.create(
                numero=4521,
                fecha=date(2025, 6, 15)
            )

    def test_mismo_numero_diferente_fecha_ok(self):
        """CP-REG-006: Un mismo número con diferente fecha es permitido."""
        registro2 = RegistroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 7, 20)
        )
        self.assertEqual(RegistroLoteria.objects.count(), 2)
        self.assertEqual(registro2.numero, 4521)

    def test_diferente_numero_misma_fecha_ok(self):
        """CP-REG-007: Un número diferente con la misma fecha es permitido."""
        registro2 = RegistroLoteria.objects.create(
            numero=9999,
            fecha=date(2025, 6, 15)
        )
        self.assertEqual(RegistroLoteria.objects.count(), 2)
        self.assertEqual(registro2.numero, 9999)

    def test_verbose_name(self):
        """Verificar los verbose_name del modelo."""
        self.assertEqual(RegistroLoteria._meta.verbose_name, "Registro de Lotería")
        self.assertEqual(RegistroLoteria._meta.verbose_name_plural, "Registros de Lotería")

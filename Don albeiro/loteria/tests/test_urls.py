from django.urls import reverse, resolve
from django.test import TestCase
from loteria import views


class URLsLoteriaTest(TestCase):
    """
    Tests de URLs — Verificación de rutas y resolución a vistas.
    Cubre: CP-URL-001 a CP-URL-009.
    """

    # ---- CU-LOT-001: Registrar ----

    def test_url_registrar_es_correcta(self):
        """CP-URL-001: La URL de registrar es /loteria/registrar/."""
        url = reverse('loteria:registrar')
        self.assertEqual(url, '/loteria/registrar/')

    def test_url_registrar_resuelve_vista_correcta(self):
        """CP-URL-002: /loteria/registrar/ resuelve a registrar_numero."""
        resolucion = resolve('/loteria/registrar/')
        self.assertEqual(resolucion.func, views.registrar_numero)

    def test_url_exito_es_correcta(self):
        """CP-URL-003: La URL de éxito es /loteria/exito/."""
        url = reverse('loteria:registro_exitoso')
        self.assertEqual(url, '/loteria/exito/')

    def test_url_exito_resuelve_vista_correcta(self):
        resolucion = resolve('/loteria/exito/')
        self.assertEqual(resolucion.func, views.registro_exitoso)

    # ---- CU-LOT-004: Listar ----

    def test_url_listado_es_correcta(self):
        """CP-URL-004: La URL de listado es /loteria/listado/."""
        url = reverse('loteria:listado')
        self.assertEqual(url, '/loteria/listado/')

    def test_url_listado_resuelve_vista_correcta(self):
        """CP-URL-005: /loteria/listado/ resuelve a listar_numeros."""
        resolucion = resolve('/loteria/listado/')
        self.assertEqual(resolucion.func, views.listar_numeros)

    # ---- CU-LOT-002: Actualizar ----

    def test_url_actualizar_con_pk(self):
        """CP-URL-006: La URL de editar incluye el pk."""
        url = reverse('loteria:actualizar', args=[1])
        self.assertEqual(url, '/loteria/1/editar/')

    def test_url_actualizar_resuelve_vista_correcta(self):
        """CP-URL-007: /loteria/1/editar/ resuelve a actualizar_numero."""
        resolucion = resolve('/loteria/1/editar/')
        self.assertEqual(resolucion.func, views.actualizar_numero)

    # ---- CU-LOT-003: Borrar ----

    def test_url_borrar_con_pk(self):
        """CP-URL-008: La URL de borrar incluye el pk."""
        url = reverse('loteria:borrar', args=[1])
        self.assertEqual(url, '/loteria/1/borrar/')

    def test_url_borrar_resuelve_vista_correcta(self):
        """CP-URL-009: /loteria/1/borrar/ resuelve a borrar_numero."""
        resolucion = resolve('/loteria/1/borrar/')
        self.assertEqual(resolucion.func, views.borrar_numero)

    # ---- Rutas adicionales ----

    def test_url_actualizacion_exitosa_es_correcta(self):
        url = reverse('loteria:actualizacion_exitosa')
        self.assertEqual(url, '/loteria/actualizado/')

    def test_url_actualizacion_exitosa_resuelve_vista_correcta(self):
        resolucion = resolve('/loteria/actualizado/')
        self.assertEqual(resolucion.func, views.actualizacion_exitosa)

    def test_app_name_es_loteria(self):
        """El namespace de la app debe ser 'loteria'."""
        url = reverse('loteria:registrar')
        self.assertTrue(url.startswith('/loteria/'))

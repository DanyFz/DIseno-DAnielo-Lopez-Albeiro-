from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from loteria.models import RegistroLoteria
from datetime import date


# =============================================================================
# CU-LOT-001: Registrar Número de Lotería — Tests de Vista
# Cubre: CP-REG-016 a CP-REG-024
# =============================================================================

class RegistrarNumeroViewTest(TestCase):
    """Tests para la vista registrar_numero — CU-LOT-001."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')

    def test_get_muestra_formulario(self):
        """CP-REG-016: GET muestra formulario vacío."""
        respuesta = self.client.get(reverse('loteria:registrar'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/registro.html')
        self.assertIn('form', respuesta.context)

    def test_post_valido_crea_registro(self):
        """CP-REG-017: POST válido crea registro en BD."""
        self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        })
        self.assertEqual(RegistroLoteria.objects.count(), 1)
        self.assertEqual(RegistroLoteria.objects.first().numero, 4521)

    def test_post_valido_asigna_usuario_auditoria(self):
        """CP-REG-018 / RN-005: POST válido asigna usuario de auditoría."""
        self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        })
        registro = RegistroLoteria.objects.first()
        self.assertEqual(registro.creado_por, self.usuario)

    def test_post_valido_redirige_a_exito(self):
        """CP-REG-019: POST válido redirige a página de éxito."""
        respuesta = self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        })
        self.assertRedirects(respuesta, reverse('loteria:registro_exitoso'))

    def test_post_valido_muestra_mensaje_exito(self):
        """CP-REG-020: POST válido muestra mensaje de éxito."""
        respuesta = self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        }, follow=True)
        self.assertContains(respuesta, "registrado exitosamente")

    def test_post_invalido_no_crea_registro(self):
        """CP-REG-021 / FA-1: POST inválido no persiste registro."""
        self.client.post(reverse('loteria:registrar'), {
            'numero': '',
            'fecha': ''
        })
        self.assertEqual(RegistroLoteria.objects.count(), 0)

    def test_post_invalido_muestra_formulario_con_errores(self):
        """CP-REG-022 / FA-1: POST inválido muestra formulario con errores."""
        respuesta = self.client.post(reverse('loteria:registrar'), {
            'numero': '',
            'fecha': ''
        })
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/registro.html')
        form = respuesta.context['form']
        self.assertFalse(form.is_valid())

    def test_post_duplicado_no_crea_registro(self):
        """CP-REG-023 / FA-2: POST duplicado no crea registro."""
        RegistroLoteria.objects.create(numero=4521, fecha=date(2025, 6, 15))
        self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        })
        self.assertEqual(RegistroLoteria.objects.count(), 1)

    def test_requiere_login(self):
        """CP-REG-024 / RN-004: Acceso sin login redirige."""
        self.client.logout()
        respuesta = self.client.get(reverse('loteria:registrar'))
        self.assertEqual(respuesta.status_code, 302)


class RegistroExitosoViewTest(TestCase):
    """Tests para la vista registro_exitoso."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')

    def test_vista_responde_ok(self):
        respuesta = self.client.get(reverse('loteria:registro_exitoso'))
        self.assertEqual(respuesta.status_code, 200)

    def test_usa_template_correcto(self):
        respuesta = self.client.get(reverse('loteria:registro_exitoso'))
        self.assertTemplateUsed(respuesta, 'loteria/exito.html')


# =============================================================================
# CU-LOT-002: Actualizar Número de Lotería — Tests de Vista
# Cubre: CP-ACT-001 a CP-ACT-010
# =============================================================================

class ActualizarNumeroViewTest(TestCase):
    """Tests para la vista actualizar_numero — CU-LOT-002."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')
        self.registro = RegistroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15),
            creado_por=self.usuario
        )

    def test_get_muestra_formulario_con_datos(self):
        """CP-ACT-001: GET muestra formulario precargado."""
        respuesta = self.client.get(
            reverse('loteria:actualizar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/editar.html')
        self.assertContains(respuesta, "4521")

    def test_post_valido_actualiza_registro(self):
        """CP-ACT-002: POST válido actualiza el registro en BD."""
        self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'}
        )
        self.registro.refresh_from_db()
        self.assertEqual(self.registro.numero, 9999)
        self.assertEqual(self.registro.fecha, date(2025, 12, 25))

    def test_post_valido_asigna_modificado_por(self):
        """CP-ACT-003 / RN-005: Auditoría — modificado_por se asigna."""
        self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'}
        )
        self.registro.refresh_from_db()
        self.assertEqual(self.registro.modificado_por, self.usuario)

    def test_post_valido_asigna_modificado_en(self):
        """CP-ACT-004 / RN-005: Auditoría — modificado_en se asigna."""
        self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'}
        )
        self.registro.refresh_from_db()
        self.assertIsNotNone(self.registro.modificado_en)

    def test_post_valido_redirige(self):
        """CP-ACT-005: POST válido redirige a éxito de actualización."""
        respuesta = self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'}
        )
        self.assertRedirects(
            respuesta, reverse('loteria:actualizacion_exitosa')
        )

    def test_post_valido_muestra_mensaje(self):
        """CP-ACT-006: POST válido muestra mensaje de éxito."""
        respuesta = self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'},
            follow=True
        )
        self.assertContains(respuesta, "actualizado exitosamente")

    def test_post_duplicado_no_actualiza(self):
        """CP-ACT-007 / FA-2: Editar generando duplicado con otro registro no actualiza."""
        RegistroLoteria.objects.create(numero=7777, fecha=date(2025, 7, 20))
        self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '7777', 'fecha': '2025-07-20'}
        )
        self.registro.refresh_from_db()
        self.assertEqual(self.registro.numero, 4521)

    def test_editar_sin_cambiar_datos(self):
        """CP-ACT-008 / RN-003: Editar sin cambiar datos no genera duplicado (borde)."""
        respuesta = self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '4521', 'fecha': '2025-06-15'}
        )
        self.assertRedirects(
            respuesta, reverse('loteria:actualizacion_exitosa')
        )

    def test_registro_inexistente_redirige(self):
        """CP-ACT-009 / FA-3: Registro no encontrado redirige al listado."""
        respuesta = self.client.get(
            reverse('loteria:actualizar', args=[9999])
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_requiere_login(self):
        """CP-ACT-010 / RN-004: Acceso sin login redirige."""
        self.client.logout()
        respuesta = self.client.get(
            reverse('loteria:actualizar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 302)


class ActualizacionExitosaViewTest(TestCase):
    """Tests para la vista actualizacion_exitosa."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')

    def test_vista_responde_ok(self):
        respuesta = self.client.get(reverse('loteria:actualizacion_exitosa'))
        self.assertEqual(respuesta.status_code, 200)

    def test_usa_template_correcto(self):
        respuesta = self.client.get(reverse('loteria:actualizacion_exitosa'))
        self.assertTemplateUsed(respuesta, 'loteria/actualizacion_exitosa.html')


# =============================================================================
# CU-LOT-003: Borrar Número de Lotería — Tests de Vista
# Cubre: CP-BOR-001 a CP-BOR-008
# =============================================================================

class BorrarNumeroViewTest(TestCase):
    """Tests para la vista borrar_numero — CU-LOT-003."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')
        self.registro = RegistroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_get_muestra_confirmacion(self):
        """CP-BOR-001 / RN-003: GET muestra confirmación sin eliminar."""
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/confirmar_borrar.html')
        self.assertEqual(RegistroLoteria.objects.count(), 1)

    def test_get_muestra_datos_del_registro(self):
        """CP-BOR-002: GET muestra datos del registro en la confirmación."""
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertContains(respuesta, "4521")

    def test_post_elimina_registro(self):
        """CP-BOR-003: POST elimina el registro de la BD."""
        self.client.post(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertEqual(RegistroLoteria.objects.count(), 0)

    def test_eliminacion_es_permanente(self):
        """CP-BOR-004 / RN-002: La eliminación es permanente."""
        pk = self.registro.pk
        self.client.post(reverse('loteria:borrar', args=[pk]))
        self.assertFalse(RegistroLoteria.objects.filter(pk=pk).exists())

    def test_post_redirige_a_listado(self):
        """CP-BOR-005: POST redirige al listado tras eliminar."""
        respuesta = self.client.post(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertRedirects(respuesta, reverse('loteria:listado'))

    def test_post_muestra_mensaje_exito(self):
        """CP-BOR-006: POST muestra mensaje de éxito."""
        respuesta = self.client.post(
            reverse('loteria:borrar', args=[self.registro.pk]),
            follow=True
        )
        self.assertContains(respuesta, "eliminado exitosamente")

    def test_registro_inexistente_redirige(self):
        """CP-BOR-007 / FA-2: Registro no encontrado redirige al listado."""
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[9999])
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_requiere_login(self):
        """CP-BOR-008 / RN-001: Acceso sin login redirige."""
        self.client.logout()
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 302)


# =============================================================================
# CU-LOT-004: Listar Números de Lotería — Tests de Vista
# Cubre: CP-LIS-001 a CP-LIS-009
# =============================================================================

class ListarNumerosViewTest(TestCase):
    """Tests para la vista listar_numeros — CU-LOT-004."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')
        self.reg1 = RegistroLoteria.objects.create(
            numero=4521, fecha=date(2025, 6, 15)
        )
        self.reg2 = RegistroLoteria.objects.create(
            numero=7777, fecha=date(2025, 7, 20)
        )

    def test_vista_responde_ok(self):
        """CP-LIS-001: Listado exitoso responde HTTP 200."""
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertEqual(respuesta.status_code, 200)

    def test_vista_usa_template_correcto(self):
        """CP-LIS-002: Template correcto utilizado."""
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertTemplateUsed(respuesta, 'loteria/listado.html')

    def test_vista_muestra_registros(self):
        """CP-LIS-003: Contenido muestra los registros."""
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertContains(respuesta, "4521")
        self.assertContains(respuesta, "7777")

    def test_contexto_contiene_registros(self):
        """CP-LIS-004: Contexto contiene clave 'registros'."""
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertIn('registros', respuesta.context)
        self.assertEqual(respuesta.context['registros'].count(), 2)

    def test_lista_vacia(self):
        """CP-LIS-005 / FA-1: Sin registros muestra mensaje vacío."""
        RegistroLoteria.objects.all().delete()
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "No hay registros")

    def test_ordenado_por_fecha_descendente(self):
        """CP-LIS-006 / RN-002: Ordenado por fecha de sorteo descendente."""
        respuesta = self.client.get(reverse('loteria:listado'))
        registros = list(respuesta.context['registros'])
        # 2025-07-20 debe aparecer antes que 2025-06-15
        self.assertEqual(registros[0].numero, 7777)
        self.assertEqual(registros[1].numero, 4521)

    def test_cada_fila_tiene_boton_editar(self):
        """CP-LIS-007 / RN-003: Cada fila muestra botón Editar."""
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertContains(respuesta, "Editar")
        # Verificar que existe el enlace a editar para cada registro
        self.assertContains(
            respuesta,
            reverse('loteria:actualizar', args=[self.reg1.pk])
        )
        self.assertContains(
            respuesta,
            reverse('loteria:actualizar', args=[self.reg2.pk])
        )

    def test_cada_fila_tiene_boton_eliminar(self):
        """CP-LIS-008 / RN-003: Cada fila muestra botón Eliminar."""
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertContains(respuesta, "Eliminar")
        # Verificar que existe el enlace a borrar para cada registro
        self.assertContains(
            respuesta,
            reverse('loteria:borrar', args=[self.reg1.pk])
        )
        self.assertContains(
            respuesta,
            reverse('loteria:borrar', args=[self.reg2.pk])
        )

    def test_requiere_login(self):
        """CP-LIS-009 / RN-001: Acceso sin login redirige."""
        self.client.logout()
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertEqual(respuesta.status_code, 302)

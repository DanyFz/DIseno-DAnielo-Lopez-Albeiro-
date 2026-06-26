from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.utils import timezone
from django.http import Http404

from .forms import RegistroLoteriaForm
from .models import RegistroLoteria


# =============================================================================
# CU-LOT-001: Registrar Número de Lotería
# =============================================================================

@login_required
def registrar_numero(request):
    """
    Vista para registrar un número de lotería.
    Implementa el flujo del diagrama de secuencia DS_Registrar:

    GET  /loteria/registrar/  → Renderiza formulario vacío
    POST /loteria/registrar/  → Valida → verifica duplicado → guarda con auditoría → redirige

    Flujos alternativos manejados:
      FA-1: Campos obligatorios vacíos     → errores de validación en el formulario
      FA-2: Número duplicado misma fecha   → mensaje de error (validación en form.clean)
      FA-3: Error de almacenamiento        → IntegrityError capturado, mensaje de error
    """

    if request.method == 'POST':
        form = RegistroLoteriaForm(request.POST)

        if form.is_valid():
            try:
                # Guardamos SIN commit para asignar los campos de auditoría primero
                registro = form.save(commit=False)

                # Auditoría: asignar el usuario actual (RN-005)
                registro.creado_por = request.user

                # Persistir en la base de datos
                registro.save()

                # Flujo exitoso → mensaje de confirmación y redirigir
                messages.success(
                    request,
                    f"✅ Número {registro.numero} registrado exitosamente para la fecha {registro.fecha}."
                )
                return redirect('loteria:registro_exitoso')

            except IntegrityError:
                # FA-3: Error de almacenamiento
                messages.error(
                    request,
                    "❌ Error al guardar el registro. Verifique que no exista un duplicado e intente nuevamente."
                )

    else:
        # GET → formulario vacío
        form = RegistroLoteriaForm()

    return render(request, 'loteria/registro.html', {'form': form})


@login_required
def registro_exitoso(request):
    """
    Vista de confirmación de registro exitoso.
    Muestra el mensaje de éxito almacenado en el framework de messages.
    """
    return render(request, 'loteria/exito.html')


# =============================================================================
# CU-LOT-004: Listar Números de Lotería
# (También sirve como paso 1 de CU-LOT-002 y CU-LOT-003)
# =============================================================================

@login_required
def listar_numeros(request):
    """
    Vista que lista todos los registros de lotería.
    Implementa el flujo del diagrama de secuencia DS_Listar:

    GET /loteria/listado/ → Consulta todos los registros → Renderiza tabla

    Flujo básico:
      1. El administrador accede al módulo de gestión de lotería.
      2. El sistema consulta todos los registros (Repo → obtenerTodos()).
      3. El sistema muestra la lista con: número, fecha del sorteo y acciones.
      4. El administrador puede editar (CU-LOT-002) o eliminar (CU-LOT-003).

    Flujo alternativo:
      FA-1: Sin registros → muestra mensaje vacío con enlace a registrar.

    Reglas de negocio:
      RN-001: Solo administradores pueden acceder.
      RN-002: Ordenado por fecha de sorteo descendente.
      RN-003: Cada fila muestra opciones de editar y eliminar.
    """
    # DS: Ctrl → Repo: obtenerTodos()
    # DS: Repo → DB: SELECT * FROM loteria ORDER BY fecha DESC
    registros = RegistroLoteria.objects.all().order_by('-fecha')
    return render(request, 'loteria/listado.html', {'registros': registros})


@login_required
def actualizar_numero(request, pk):
    """
    Vista para actualizar un número de lotería existente.
    Implementa el flujo del diagrama de secuencia DS_Actualizar:

    GET  /loteria/<pk>/editar/  → Busca registro por id → Renderiza formulario con datos precargados
    POST /loteria/<pk>/editar/  → Valida → verifica duplicado (excludeId) → guarda con auditoría → redirige

    Flujos alternativos manejados:
      FA-1: Campos obligatorios vacíos      → errores de validación en el formulario
      FA-2: Duplicado detectado             → mensaje de error (validación en form.clean con exclude)
      FA-3: Registro no encontrado          → mensaje de error y redirige al listado
    """

    # Paso del DS: Ctrl → Repo: buscarPorId(id)
    # FA-3: Si el registro no existe → mostrar error y redirigir al listado
    try:
        registro = get_object_or_404(RegistroLoteria, pk=pk)
    except Http404:
        messages.error(
            request,
            "❌ El registro que intentas editar no existe en el sistema."
        )
        return redirect('loteria:listado')

    if request.method == 'POST':
        # Paso del DS: POST /loteria/{id}/editar {numero, fecha}
        form = RegistroLoteriaForm(request.POST, instance=registro)

        if form.is_valid():
            try:
                # Guardamos SIN commit para asignar auditoría de modificación
                registro_actualizado = form.save(commit=False)

                # Auditoría: asignar usuario y fecha de modificación (RN-005)
                # DS: Ctrl → Aud: obtenerContextoAuditoria() → {usuarioActual, fechaHoraActual}
                registro_actualizado.modificado_por = request.user
                registro_actualizado.modificado_en = timezone.now()

                # DS: Ctrl → Repo: actualizar(id, numero, fecha, auditoria)
                registro_actualizado.save()

                # Flujo exitoso → mensaje de confirmación y redirigir
                messages.success(
                    request,
                    f"✅ Número {registro_actualizado.numero} actualizado exitosamente."
                )
                return redirect('loteria:actualizacion_exitosa')

            except IntegrityError:
                # Error de BD inesperado
                messages.error(
                    request,
                    "❌ Error al actualizar el registro. Intente nuevamente."
                )

    else:
        # GET → formulario con datos actuales precargados
        # DS: Ctrl → UI: renderFormularioEdicion(datosActuales)
        form = RegistroLoteriaForm(instance=registro)

    return render(request, 'loteria/editar.html', {
        'form': form,
        'registro': registro,
    })


@login_required
def actualizacion_exitosa(request):
    """
    Vista de confirmación de actualización exitosa.
    DS: Ctrl → UI: redirigir / mostrarConfirmacion()
    """
    return render(request, 'loteria/actualizacion_exitosa.html')


# =============================================================================
# CU-LOT-003: Borrar Número de Lotería
# =============================================================================

@login_required
def borrar_numero(request, pk):
    """
    Vista para eliminar un número de lotería.
    Implementa el flujo del diagrama de secuencia DS_Borrar:

    GET  /loteria/<pk>/borrar/  → Busca registro → Muestra pantalla de confirmación
    POST /loteria/<pk>/borrar/  → Elimina el registro → Redirige al listado con mensaje

    Flujos alternativos manejados:
      FA-1: Administrador cancela           → botón "Cancelar" en template redirige al listado
      FA-2: Registro no encontrado          → mensaje de error y redirige al listado
      FA-3: Error de eliminación            → Exception capturada, mensaje de error
    """

    # DS: Ctrl → Repo: buscarPorId(id)
    # FA-2: Si el registro no existe → mostrar error y redirigir al listado
    try:
        registro = get_object_or_404(RegistroLoteria, pk=pk)
    except Http404:
        messages.error(
            request,
            "❌ El registro que intentas eliminar no existe en el sistema."
        )
        return redirect('loteria:listado')

    if request.method == 'POST':
        # DS: Admin selecciona "Sí, eliminar" → POST /loteria/{id}/borrar
        # Guardamos los datos antes de eliminar para mostrar en el mensaje
        numero_eliminado = registro.numero
        fecha_eliminada = registro.fecha

        try:
            # DS: Ctrl → Repo: eliminar(id) → DELETE FROM loteria WHERE id=?
            registro.delete()

            # Flujo exitoso → mensaje de confirmación y redirigir al listado
            messages.success(
                request,
                f"✅ Número {numero_eliminado} (fecha: {fecha_eliminada}) eliminado exitosamente."
            )
            return redirect('loteria:listado')

        except Exception:
            # FA-3: Error de eliminación en base de datos
            messages.error(
                request,
                "❌ Error al eliminar el registro. Intente nuevamente."
            )
            return redirect('loteria:listado')

    # GET → Mostrar pantalla de confirmación con datos del registro
    # DS: Ctrl → UI: renderPantallaConfirmacion(numero, fecha)
    return render(request, 'loteria/confirmar_borrar.html', {
        'registro': registro,
    })


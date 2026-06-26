Nombre: Listar Números de Lotería

ID: CU-LOT-004

Actor principal: Administrador del Sistema

Nivel: Objetivo de usuario

Precondición: El administrador ha iniciado sesión en el sistema.

Postcondición (éxito): El sistema muestra la lista completa de números de lotería registrados ordenados por fecha.

Postcondición (falla): El sistema muestra un mensaje indicando que no hay registros disponibles.
Flujo básico:
PasoAcción1El administrador accede al módulo de gestión de lotería.2El sistema consulta todos los números de lotería registrados en la base de datos.3El sistema muestra la lista con los campos: número, fecha del sorteo y acciones disponibles.4El administrador puede seleccionar un registro para editarlo o eliminarlo.
Flujos alternativos:
FA-1 — Sin registros:

En el paso 2, si no existe ningún registro en la base de datos, el sistema muestra un mensaje indicando que no hay números registrados y ofrece el enlace para registrar el primero.
Reglas de negocio:

RN-001: Solo usuarios con rol Administrador pueden acceder a este caso de uso.
RN-002: La lista se ordena por fecha de sorteo de más reciente a más antigua.
RN-003: Cada fila debe mostrar las opciones de editar y eliminar.
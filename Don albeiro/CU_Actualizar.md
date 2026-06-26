Nombre: Actualizar Número de Lotería

ID: CU-LOT-002

Actor principal: Administrador del Sistema

Nivel: Objetivo de usuario

Precondición: El administrador ha iniciado sesión y existe al menos un número de lotería registrado en el sistema.

Postcondición (éxito): El número de lotería queda actualizado en la base de datos con los nuevos valores y la fecha de modificación.

Postcondición (falla): El sistema no modifica ningún dato; el formulario permanece activo con los mensajes de validación correspondientes.
Flujo básico:
PasoAcción1El administrador accede al listado de números de lotería.2El administrador selecciona el número que desea modificar.3El sistema despliega el formulario de edición con los datos actuales precargados.4El administrador modifica los campos que requiere actualizar.5El administrador selecciona la opción "Guardar cambios".6El sistema valida que los campos obligatorios estén completos y con formato correcto.7El sistema verifica que el nuevo valor no genere un duplicado con otro registro existente.8El sistema actualiza el registro guardando la fecha de modificación.9El sistema muestra un mensaje de confirmación de actualización exitosa.
Flujos alternativos:
FA-1 — Campos obligatorios vacíos:

En el paso 6, si uno o más campos obligatorios están vacíos, el sistema marca los campos faltantes y muestra mensajes de validación. El caso de uso retorna al paso 4.
FA-2 — Duplicado detectado:

En el paso 7, si los nuevos datos generan un duplicado con otro registro distinto, el sistema cancela la operación y muestra un mensaje informativo. El caso de uso retorna al paso 4.
FA-3 — Registro no encontrado:

En el paso 2, si el registro ya no existe en la base de datos, el sistema muestra un mensaje de error y redirige al listado.
Reglas de negocio:

RN-001: El número de lotería y la fecha del sorteo son campos obligatorios.
RN-002: El número debe ser un entero positivo mayor a cero.
RN-003: No se permite que la edición genere un duplicado con otro registro existente.
RN-004: Solo usuarios con rol Administrador pueden ejecutar este caso de uso.
RN-005: El sistema captura automáticamente la fecha de modificación.
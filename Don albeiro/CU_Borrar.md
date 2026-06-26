Nombre: Borrar Número de Lotería

ID: CU-LOT-003

Actor principal: Administrador del Sistema

Nivel: Objetivo de usuario

Precondición: El administrador ha iniciado sesión y existe al menos un número de lotería registrado en el sistema.

Postcondición (éxito): El número de lotería es eliminado permanentemente de la base de datos.

Postcondición (falla): El sistema no elimina ningún dato y muestra el mensaje de error correspondiente.
Flujo básico:
PasoAcción1El administrador accede al listado de números de lotería.2El administrador selecciona el número que desea eliminar.3El sistema despliega una pantalla de confirmación mostrando los datos del registro.4El administrador confirma la eliminación seleccionando "Sí, eliminar".5El sistema elimina el registro de la base de datos.6El sistema muestra un mensaje de confirmación de eliminación exitosa.7El sistema redirige al administrador al listado actualizado.
Flujos alternativos:
FA-1 — Administrador cancela la operación:

En el paso 4, si el administrador selecciona "Cancelar", el sistema descarta la operación y redirige al listado sin realizar cambios.
FA-2 — Registro no encontrado:

En el paso 2, si el registro ya no existe, el sistema muestra un mensaje de error y redirige al listado.
FA-3 — Error de eliminación:

En el paso 5, si ocurre un error al eliminar en la base de datos, el sistema muestra un mensaje de error general. El caso de uso finaliza.
Reglas de negocio:

RN-001: Solo usuarios con rol Administrador pueden ejecutar este caso de uso.
RN-002: La eliminación es permanente; no existe papelera de reciclaje.
RN-003: El sistema debe solicitar confirmación explícita antes de eliminar.
Nombre: Registrar Número de Lotería

ID: CU-LOT-001

Actor principal: Administrador del Sistema

Nivel: Objetivo de usuario

Precondición: El administrador ha iniciado sesión en el sistema y se encuentra en la pantalla principal de gestión de lotería.

Postcondición (éxito): El número de lotería queda persistido en la base de datos con su fecha de sorteo, fecha de creación y usuario responsable.

Postcondición (falla): El sistema no registra ningún dato; el formulario permanece activo con los mensajes de validación correspondientes.
Flujo básico:
PasoAcción1El administrador accede al módulo de gestión de lotería.2El sistema despliega el formulario de registro de número.3El administrador ingresa el número de lotería y la fecha del sorteo.4El administrador selecciona la opción "Guardar".5El sistema valida que los campos obligatorios estén completos y con formato correcto.6El sistema verifica que no exista un número duplicado para la misma fecha.7El sistema registra el número de lotería asignando fecha de creación y usuario responsable.8El sistema muestra un mensaje de confirmación de registro exitoso.
Flujos alternativos:
FA-1 — Campos obligatorios vacíos:

En el paso 5, si uno o más campos obligatorios están vacíos, el sistema marca visualmente cada campo faltante y despliega un mensaje de validación. El caso de uso retorna al paso 3.
FA-2 — Número duplicado para la misma fecha:

En el paso 6, si ya existe ese número registrado para la misma fecha de sorteo, el sistema cancela la operación y muestra un mensaje informando el duplicado. El caso de uso retorna al paso 3.
FA-3 — Error de almacenamiento:

En el paso 7, si ocurre un error al guardar en la base de datos, el sistema muestra un mensaje de error general. El caso de uso finaliza.
Reglas de negocio:

RN-001: El número de lotería y la fecha del sorteo son campos obligatorios.
RN-002: El número debe ser un entero positivo mayor a cero.
RN-003: No se permite registrar el mismo número para la misma fecha de sorteo.
RN-004: Solo usuarios con rol Administrador pueden ejecutar este caso de uso.
RN-005: El sistema captura automáticamente la fecha de creación y el usuario responsable.
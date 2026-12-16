# Automatizaciones de la KMV 2.0 (AU-xx)

Estado 2026-11-18 15:50. Qué automatizaciones necesita cada hoja de la 2.0 ahora que el trabajo está repartido en hojas de equipo. Sale de las automatizaciones de la 1.0 (hoja `PROJECT KMV 1.0.0` y hojas `Engineering Plan` 2026, leídas por API), de las 6 que ya armó el usuario en la maestra 2.0 y del historial 2026. Las crea el usuario en cada hoja: `Automation` > `Create workflow from scratch`. Nombres y textos en inglés. Vistas: `VISTAS_KMV_2.0.md`; estado general: `KMV_2.0.md`.

Prioridad de cada una: obligatoria (sin ella se pierde algo que hoy existe), recomendada (ayuda clara) u opcional.

## Reglas generales

- AU-00a: un flujo tiene un solo disparador (`Trigger`); dentro puede tener condiciones y varias acciones en orden (por ejemplo, registrar una fecha y avisar).
- AU-00b: lo que escribe el servicio (filas nuevas en las hojas de equipo, datos copiados, estados que vuelven a la maestra, el ID) también dispara automatizaciones, igual que si lo escribiera una persona.
- AU-00c: cada aviso sale de la hoja donde trabaja quien lo recibe y lleva el enlace a su vista. Por eso los avisos de permisos, Records y Design Ticket pasan de la maestra a su hoja: allí la fila sólo existe cuando ya tiene su ID (nunca llega un `Pending ID`) y la persona la encuentra en su vista. Un mismo aviso no debe quedar en las dos hojas: llegarían dos correos.
- AU-00d: `Alert someone` > `Contacts in a cell` usa el correo guardado en la celda. Quién aparece en `Designers`, `Permitting Team`, `Records Owner` y `DT Owner` se maneja en `Contact List` (`KMV_2.0.md` K2-89): una persona sin correo no recibe avisos.
- AU-00e: el enlace de cada vista se copia desde la vista ya armada (el de la 1.0 apunta a las vistas viejas).
- AU-00f: no usar como disparador una columna con `TODAY()` (`QC # Days`, `Process # Days` y las demás de días): cambia sola cada día. Se usa el estado o la fecha de origen.
- AU-00g: `Client | Status Update` escribe a los contactos reales de cada cliente (`Client Access` sale de `Customer List`). En el prototipo se deja apagada, o se prueba con un cliente cuyos contactos sean internos.
- AU-00h: en los textos se insertan campos con `{{`: por ejemplo `{{Tracking Project}}`.
- AU-00i: alcance: las 6 hojas de la carpeta `PROJECT KMV 2.0 - Prototype`. Los reportes de `Reports` no admiten automatizaciones (sólo queda `KMV 2.0 | Design Projects`, fuente de la vista `DESIGN`; los demás se borraron el 2026-11-25, K2-104); la carpeta `List` tiene desde el 2026-11-25 los catálogos de la 2.0; los catálogos (`Contact List`, `Customer List`, `Project Status Catalog`) no necesitan.
- AU-00j (2026-11-22, confirmado por el usuario): `Automation permissions` (engranaje en `Automation` > `Manage workflows`) va en `Unrestricted`, como ya están sus automatizaciones: así el aviso llega también a quien entra con un correo personal (hotmail), que no es usuario de la organización y sólo tiene compartida la vista, no la hoja. Con `Restricted` (el valor por defecto) sólo avisa a quien ve la hoja, y Smartsheet no dice si compartir la vista cuenta. Es un ajuste por hoja: revisarlo en cada una de las 6 hojas de la 2.0 al armar sus automatizaciones. En la 1.0 cada equipo usaba dos columnas para asignar y avisar; en la 2.0 la misma columna de contacto sirve para las dos cosas (AU-00d): `Designers` (varios contactos), `Permitting Team`, `Records Owner` y `DT Owner` son de contacto en la maestra y en sus copias bloqueadas de las hojas de equipo (comprobado por API, 2026-11-22). Confirmado por el usuario el 2026-11-22 en las hojas de la 2.0.
- AU-00k (2026-11-25, pregunta del usuario: si esta sesión también tiene acceso): cualquier sesión con el conector de Smartsheet puede leer, crear, cambiar, encender, apagar y borrar automatizaciones (`get_workflows`, `create_workflow`, `update_workflow`, `enable_workflow`, `disable_workflow`, `delete_workflow`).
  - Una sola sesión las edita a la vez: `update_workflow` reemplaza la definición completa y pisaría lo que otra haya cambiado.
  - Playwright (`herramientas/smartsheet_ui/`) no hace falta para esto: es para lo que la API no permite (Dynamic Views, formato condicional, Admin Center), con autorización del usuario en cada tarea.

## Lo que ya está armado en la maestra (revisión de la captura)

- AU-01: `Auto | Default Engineer` y `Auto | Default Surveyor.`: se quedan en la maestra (AU-10, AU-11). Quitar el punto final del segundo nombre.
- AU-02: `AUTO | QC ALERT`: hoy se dispara cuando cambia `QC # Days`, que es fórmula con `TODAY()` (AU-00f). Rehacer como AU-15.
- AU-03: `DV | New Project`: hoy avisa a una persona fija. Debe avisar a `Contacts in a cell` `Designers`, como en la 1.0 (AU-12 y AU-13).
- AU-04: `DV | New Records Request`: hoy se dispara con cualquier cambio de la fila. Pasa a la hoja de Records (AU-40); en la maestra se borra.
- AU-05: `DV | New Task Permitting Team`: pasa a la hoja `Permits` (AU-20); en la maestra se borra.
- AU-06: falta `Client | Status Update` (AU-14).
- AU-07 (2026-11-24 18:25, lectura por API antes de la prueba en vivo): 0 avisos encendidos de 19 en las seis hojas de la 2.0 (maestra 7, `Permits` 3, Records 2, `Billing` 2, `MOT & Packages` 4, `Design Tickets` 1). Por eso la prueba no mandó correos. La API de avisos no muestra los flujos con otras acciones.
- AU-08 (2026-11-25, revisión de un informe de otra sesión sobre las automatizaciones de la maestra; verificado con `get_workflows` en las seis hojas):
  - Encendidas sólo `Auto | Default Engineer` y `Auto | Default Surveyor`; las demás, apagadas.
  - `DV | New Records Request` y `DV | New Task Permitting Team` de la maestra no se corrigen: se borran (AU-04, AU-05), con confirmación del usuario porque no se puede deshacer.
    - Sus versiones buenas ya existen, apagadas, en Records (AU-40: dispara cuando cambia `Records Owner`) y en `Permits` (AU-20: asunto con `Tracking Project`, `Project Name` y `Agency`, enlace a `PERMITS TEAM`).
    - En esas hojas la fila sólo existe cuando el pedido tiene agencia e ID.
    - Si se encienden las dos versiones, llegan dos correos.
  - `DT Owner` sí tiene aviso: `DV | New Design Ticket` en `Design Tickets` (AU-60), apagada. Desde K2-99 avisa una vez por proyecto.
  - `Client | Status Update`: no se agrega `Row Level = 0`.
    - Los estados de cada permiso viven en las filas hijas y vuelven solos desde `Permits` y `MOT & Packages` (AU-14, AU-00b): con esa condición el cliente dejaría de enterarse de sus permisos.
    - Un correo por permiso es lo que pasaba en la 1.0.
    - Sugerido: `{{Agency}}` en el asunto.
    - La lista de 21 estados viene de la 1.0; la revisa la coordinación.
    - `Client Access` ya entrega contactos con correo (la API muestra correo en 14 filas).
    - Prueba de entrega sin escribirle a clientes: un correo interno en `Client Contacts` de `OT-Others` (hoy sin contactos), la condición temporal `Customer` = `OT-Others`, y un cambio de estado en `KMV-26-0008`. Después se quitan las dos cosas.
  - De acuerdo:
    - `Default Engineer` y `Default Surveyor` también cuando cambia `Type of Project`, con su condición "en blanco" (ya está) para no pisar una elección.
    - `Stable Tracking Project` `is not blank` en `DV | New Project (ID assigned)`.
  - `Alert | QC overdue` quedó a 1 día (AU-16 decía 2): lo elige el usuario. Para un recordatorio diario hace falta un disparador recurrente con `QC IN` pasada y `QC OUT` en blanco.
  - Contactos sin correo: desde K2-89 las cuatro listas de asignación sólo ofrecen personas activas con correo, así que ya no puede quedar asignado alguien sin correo.
  - Aplicado por la otra sesión y comprobado con `get_workflows` (2026-11-25 16:55):
    - `Default Engineer` y `Default Surveyor` se disparan al agregar la fila o cuando `Type of Project` pasa a `KMV-P` o `KMV-Miscellaneous`; conservan "en blanco" y siguen encendidas.
    - `DV | New Project (ID assigned)` tiene `Stable Tracking Project` `is not blank` y sigue apagada.
    - Nada más cambió.
  - Precisión sobre `{{Agency}}` en el asunto de `Client | Status Update`: en las filas de proyecto `Agency` suele estar vacía, y el asunto quedaría "Project Update – KMV-26-0008 – : COMPLETE". La agencia ya va en los campos del correo; si se quiere más visible, mejor una línea `Agency: {{Agency}}` en el mensaje que en el asunto.
  - Pendiente del usuario: borrar los dos avisos viejos de la maestra (recomendado) y elegir el plazo de `Alert | QC overdue`, con un solo aviso o recordatorio diario.
- AU-09 (2026-11-25, pedido del usuario: leer todas las automatizaciones, poner en cada aviso la vista de quien lo recibe y borrar lo que ya no hace falta; con el conector de Smartsheet):
  - Regla: cada aviso enlaza la vista de quien lo recibe (enlaces en VISTAS VK-00w).
    - Diseñadores y QC: `DESIGN`.
    - Equipo de permisos: `PERMITS TEAM`.
    - Coordinación: `PERMITS` o `PROJECTS`.
    - `Records Owner`: `RECORDS`.
    - `DT Owner`: `DESIGN TICKETS`.
    - MOT y paquetes: `MOT & PACKAGES`.
    - Facturación: `BILLING`.
    - Cliente: `CUSTOMERS`.
  - Comprobados correctos los 14 avisos que ya tenían enlace.
  - Agregados, siguen apagados y se releyeron después de guardar:
    - `AUTO | QC ALERT`: `DESIGN`, y en el mensaje `Tracking Project` y `Project Name`.
    - `Alert | Permit Needs Revision`: `DESIGN`.
    - `Alert | Permit Expiring`: `PERMITS TEAM` para el equipo y `PERMITS` para la coordinación.
  - Borrado: `DV | New Task Permitting Team` de la maestra (AU-05).
  - Sin borrar: `DV | New Records Request` de la maestra (AU-04). El control de permisos de la sesión bloqueó el borrado. Queda apagada; la borra el usuario en `Automation` > `Manage workflows`, o se reintenta con su permiso. Borrada por el usuario el 2026-11-25.
  - Estado: maestra 9 automatizaciones (encendidas sólo `Default Engineer` y `Default Surveyor`), `Permits` 4, Records 5, `MOT & Packages` 7, `Billing` 2 y `Design Tickets` 1.
- AU-88 (2026-11-25, pedido del usuario: encender las que se puedan o deban prender; numerada AU-10 por error hasta el 2026-11-30, cuando se renumeró porque AU-10 es `Auto | Default Engineer`):
  - Encendidas las 8 que sólo llenan datos y no le escriben a nadie:
    - `Auto | QC IN date` (maestra).
    - `Auto | Revision Request Date` (`Permits`).
    - `Auto | LT Records on status`, `Auto | LT Records on PRR #` y `Auto | LT Records on Future Project #` (Records).
    - `Auto | Package Request Date`, `Auto | MOT Request Date` y `Auto | Packages Completed` (`MOT & Packages`).
  - Ya estaban encendidas `Default Engineer` y `Default Surveyor`: 10 encendidas en total.
  - Siguen apagadas las que mandan correo, porque el usuario pidió probar por ahora sólo con su contacto:
    - Por celda de contacto (le escriben a quien esté asignado en la fila): `DV | New Project`, `DV | New Project (ID assigned)`, `DV | New Task Permitting Team` (`Permits`), `Alert | Permit Needs Revision`, `Alert | Permit Expiring`, `DV | New Records Request` (Records), `Alert | Records Reminder` y `DV | New Design Ticket`.
    - A una persona fija: `AUTO | QC ALERT`, `Alert | QC overdue`, los cuatro avisos de `MOT & Packages` y los dos de `Billing`.
  - `Client | Status Update` queda apagada hasta que la coordinación revise los estados y se haga la prueba con `OT-Others` (AU-08).
  - `DV | New Records Request` de la maestra: borrada por el usuario (AU-09).
- AU-88b (2026-12-01, pedido del usuario: comprobar que cada aviso lleve la vista correcta, después de encender la mayoría; sólo lectura, con el conector y con Playwright, `dv_list.js` y `dv_dump.js`):
  - Estado: 28 automatizaciones, 21 encendidas.
    - Maestra: las 9 encendidas, incluidas `Client | Status Update` y `DV | Project Needs Designer`.
    - `Permits`: las 4 encendidas.
    - `MOT & Packages`: 3 de 7 encendidas; siguen apagados los cuatro avisos.
    - Records: 4 de 5 encendidas; sigue apagado `Alert | Records Reminder`.
    - `Billing`: las 2 apagadas.
    - `Design Tickets`: 1 de 1 encendida.
  - Las 10 vistas existen, con el nombre y el origen esperados. Restricción por usuario:
    - `DESIGN`: por `Designers`.
    - `PERMITS TEAM`: por `Permitting Team`.
    - `RECORDS`: por `Records Owner`.
    - `DESIGN TICKETS`: por `DT Owner`.
    - `CUSTOMERS`: por `Client Access`.
    - Sin restricción: `PROJECTS`, `PERMITS`, `DESIGN COORDINATION`, `MOT & PACKAGES` y `BILLING`.
  - Correctos (la vista es la de quien recibe el aviso):
    - `DV | New Project` y `DV | New Project (ID assigned)`: `DESIGN`.
    - `Alert | Permit Needs Revision`: `DESIGN`.
    - `DV | Project Needs Designer`: `DESIGN COORDINATION`.
    - `DV | New Task Permitting Team`: `PERMITS TEAM`.
    - `Alert | Permit Expiring`: `PERMITS TEAM` para el equipo y `PERMITS` para la coordinación.
    - Los cuatro de `MOT & Packages`: `MOT & PACKAGES`.
    - `DV | New Records Request` y `Alert | Records Reminder`: `RECORDS`.
    - Los dos de `Billing`: `BILLING`.
    - `DV | New Design Ticket`: `DESIGN TICKETS`.
    - `Client | Status Update`: `CUSTOMERS`.
  - Incorrectos: `AUTO | QC ALERT` (al ingeniero y a la coordinación de diseño) y `Alert | QC overdue` (al ingeniero) enlazan `DESIGN`.
    - Esa vista sólo muestra las filas donde quien entra figura en `Designers`, y ninguno de los dos figura allí: la verían vacía.
    - La vista que les corresponde es `DESIGN COORDINATION`: muestra todos los proyectos sin restricción y permite editar `QC IN` y `QC OUT`.
    - Corregido el 2026-12-01 (el usuario: "haz lo que debas hacer, hoy se presenta el prototipo"): los dos enlazan `DESIGN COORDINATION`. Se cambió sólo el enlace del mensaje, con el conector (`update_workflow`); se releyeron después de guardar y siguen encendidos.
  - `Client | Status Update` queda encendida, como la dejó el usuario: hoy sólo le escribe a cuentas internas de la empresa.
  - `AUTO | QC ALERT` y `Auto | QC IN date` (pregunta del usuario: si son lo mismo, para borrar una): no lo son. Se disparan igual (`Project Status` pasa a `2. Design Needs QC`), pero la primera manda el correo y la segunda pone la fecha en `QC IN` si está vacía. De esa fecha salen `QC # Days` y `Alert | QC overdue`. No se borró ninguna. Juntarlas obligaría a repetir el correo en dos ramas.
  - Encendidas las 7 que faltaban (2026-12-01, pedido del usuario: "si faltan activar automatizaciones, actívalas"): los cuatro avisos de `MOT & Packages`, `Alert | Records Reminder` y los dos de `Billing`. Sus destinatarios ya eran los decididos: la persona de MOT y paquetes (AU-86), el `Records Owner` y el ingeniero (AU-87). Releídas: las 28 encendidas. `Automation permissions` (AU-00j) sólo se ve en la pantalla y no se volvió a revisar.
  - Accesos: `PROJECTS`, `PERMITS`, `DESIGN COORDINATION`, `DESIGN`, `PERMITS TEAM`, `BILLING` y `DESIGN TICKETS` sólo los tiene el dueño. `MOT & PACKAGES` tiene 2 personas, `RECORDS` 2 personas y un grupo, y `CUSTOMERS` 1 persona y un grupo. Quien reciba un aviso de una vista no compartida con él verá el enlace, pero no podrá abrirla.
  - Con los datos de prueba, `Client | Status Update` le escribe a las personas de `Client Access` de `CC-Crown Castle` y `BS-Blue Stream`. Son cuentas internas de la empresa, que también están en `Permitting Team`, no del cliente; igual les llegaría cada cambio de estado de prueba.
  - Los avisos por celda de contacto también les llegan a otras personas asignadas en las filas de prueba, no sólo al usuario: diseñadores, equipo de permisos y `Records Owner`.
- AU-88c (2026-12-16; leído por API antes de borrar las vistas, sólo lectura: 35 hojas de Pruebas y 66 dashboards):
  - Las vistas: el usuario dejó sólo `DESIGN` y `PERMITS TEAM` (`KMV_2.0.md` K2-111).
  - Ningún dashboard enlazaba una vista. 18 avisos encendidos llevan enlace a una vista.
  - Siguen bien (enlazan una vista que se queda):
    - `DV | New Project` y `DV | New Project (ID assigned)`: `DESIGN`.
    - `Alert | Permit Needs Revision`: `DESIGN`.
    - `DV | New Task Permitting Team`: `PERMITS TEAM`.
  - Quedaron con el enlace a una vista borrada, todos encendidos (14):
    - Maestra: `DV | Project Needs Designer`, `AUTO | QC ALERT` y `Alert | QC overdue` (`DESIGN COORDINATION`); `Client | Status Update` (`CUSTOMERS`).
    - `Permits`: `Alert | Permit Expiring`, sólo en el correo a la coordinación (`PERMITS`); el del equipo sigue con `PERMITS TEAM`.
    - `MOT & Packages`: `DV | New Package`, `DV | New MOT`, `Alert | MOT Needs QC` y `Alert | MOT Design Completed`.
    - `Records Requests`: `DV | New Records Request` y `Alert | Records Reminder`.
    - `Billing`: `Alert | Ready to send invoice` y `Alert | Sent without payment (weekly)`.
    - `Design Tickets`: `DV | New Design Ticket`.
  - No se tocaron. Decisión del usuario (2026-12-16): por ahora se dejan como están, encendidos y con el enlace roto, mientras esté documentado. Más adelante se decide si se apagan, se les quita el enlace o se apuntan a otra cosa.

## Maestra `PROJECT KMV 2.0 (Prototype)`

- AU-10 `Auto | Default Engineer` (obligatoria; ya creada).
  - Trigger: `When rows are added`.
  - Conditions: `Engineer` `is blank`; `Type of Project` `is one of` `KMV-P`, `KMV-Miscellaneous`.
  - Action: `Change cell value`: `Engineer` = la persona por defecto.
- AU-11 `Auto | Default Surveyor` (obligatoria; ya creada): igual que AU-10 con `Surveyor`.
- AU-12 `DV | New Project` (obligatoria; viene de la 1.0).
  - Trigger: `When rows are added or changed` > `Designers` changes (to any value).
  - Conditions: `Designers` `is not blank`; `Stable Tracking Project` `is not blank`; `Type of Project` `is one of` `KMV-P`, `KMV-Miscellaneous`.
  - Action: `Alert someone` > `Contacts in a cell`: `Designers`.
  - Subject: `New Task: {{Tracking Project}} – {{Project Name}}`.
  - Message: `You have a new task: "NEW PROJECT"`, más el enlace de la vista `DESIGN`.
  - Fields: `Tracking Project`, `Linked Tracking`, `Project Name`, `Project Address`, `City`, `County`, `Design Ticket`, `Project Status`.
- AU-13 `DV | New Project (ID assigned)` (obligatoria; nueva). Cubre el proyecto creado con diseñador antes de tener ID: AU-12 lo salta por su condición y este avisa cuando llega el ID.
  - Diferencia con AU-12 (pregunta del usuario, 2026-11-25): AU-12 avisa cuando se asigna o cambia el diseñador de un proyecto que ya tiene ID. AU-13 avisa cuando el servicio pone el ID a un proyecto que ya traía diseñador (lo normal al crearlo desde `PROJECTS`).
  - Entre las dos, el diseñador recibe un solo correo y siempre con el ID, nunca con `Pending ID`.
  - Con varios diseñadores, sumar uno vuelve a disparar AU-12 para todos.
  - Trigger: `When rows are added or changed` > `Stable Tracking Project` changes.
  - Conditions: `Designers` `is not blank`; `Type of Project` `is one of` `KMV-P`, `KMV-Miscellaneous`.
  - Action, subject, message y fields: los de AU-12.
- AU-14 `Client | Status Update` (obligatoria en producción; viene de la 1.0; apagada en el prototipo, AU-00g).
  - Trigger: `When rows are changed` > `Project Status` changes to uno de los 21 estados que ya usaba la 1.0 (los de cara al cliente: trámite, permiso, MOT aprobado, cierre y cancelación; no los internos de diseño).
  - Conditions: `Client Access` `is not blank`.
  - Action: `Alert someone` > `Contacts in a cell`: `Client Access`.
  - Subject: `Project Update – {{Tracking Project}}: {{Project Status}}`.
  - Message: el de la 1.0 (saludo; `Project`, `Tracking #` y `Current status`; enlace de la vista de clientes de la 2.0, que falta armar: `KMV_2.0.md` K2-87b).
  - En la 2.0 el estado de cada permiso vuelve solo desde `Permits` y `MOT & Packages` (AU-00b), así que el cliente recibe lo mismo que en la 1.0.
- AU-15 `AUTO | QC ALERT` (recomendada; rehecha).
  - Trigger: `When rows are added or changed` > `Project Status` changes to `2. Design Needs QC`.
  - Action: `Alert someone` > a la persona de QC (persona fija). Decisión del usuario (2026-11-18): mientras la persona de QC no tenga correo en `Contact List`, el aviso va a una persona provisional; la coordinación no se suma a AU-15 ni a AU-16.
  - Va en dos flujos con el mismo disparador: éste avisa y `Auto | QC IN date` registra la fecha en `QC IN` si está vacía (Smartsheet no aceptó las dos acciones en un solo flujo).
  - Fields: `Tracking Project`, `Project Name`, `Designers`, `QC IN`.
- AU-16 `Alert | QC overdue` (opcional; nueva; es lo que buscaba `QC # Days`).
  - Trigger: `When a date is reached`: 2 días después de `QC IN`.
  - Conditions: `QC OUT` `is blank`.
  - Action: `Alert someone` > la persona de QC (ver AU-15). Hora: 9:00.
- AU-17 `DV | Project Needs Designer` (creada el 2026-11-30, apagada; la enciende el usuario; K2-108). Encendida el 2026-12-01 (AU-88b).
  - Trigger: `When rows are added or changed` > `Stable Tracking Project` changes (cuando el servicio pone el ID).
  - Conditions: `Designers` `is blank`; `Stable Tracking Project` `is not blank`; `Type of Project` `is one of` `KMV-P`, `KMV-Miscellaneous`.
  - Action: `Alert someone` > la coordinación de diseño (persona fija).
  - Subject: `Project needs a designer: {{Tracking Project}} – {{Project Name}}`; mensaje con el enlace a `DESIGN COORDINATION`.
  - Cuando la coordinación asigna, AU-12 avisa al diseñador.

## `Permits (Prototype)`

- AU-20 `DV | New Task Permitting Team` (obligatoria; viene de la maestra de la 1.0).
  - Trigger: `When rows are added or changed` > `Permitting Team` changes. Sirve para la fila nueva y para una reasignación (el servicio copia el cambio desde la maestra).
  - Conditions: `Permitting Team` `is not blank`.
  - Action: `Alert someone` > `Contacts in a cell`: `Permitting Team`.
  - Subject: `New Task: {{Tracking Project}} – {{Project Name}} – {{Agency}}`.
  - Message: `You have a new task: "PERMIT"`, más el enlace de la vista `PERMITS TEAM`.
  - Fields: `Tracking Project`, `Linked Tracking`, `Type of Project`, `Agency`, `Project Name`, `Project Address`, `City`, `County`, `Permit Status`, `LT`.
- AU-21 `Alert | Permit Needs Revision` (recomendada; nueva). La revisión la hace diseño, así que se le avisa al instante.
  - Trigger: `When rows are added or changed` > `Permit Status` changes to `4. Permit Needs Revision`.
  - Action: `Alert someone` > `Contacts in a cell`: `Designers`.
  - Subject: `Revision requested: {{Tracking Project}} – {{Agency}}`.
  - Fields: `Tracking Project`, `Agency`, `Project Name`, `Revision Stage`, `Permitting Team`.
- AU-22 `Auto | Revision Request Date` (opcional; nueva). Un flujo con dos caminos de condición, aparte de AU-21 (Smartsheet no aceptó registrar la fecha y avisar en el mismo flujo):
  - Trigger: el de AU-21.
  - Camino 1: `1st Revision Req` `is blank` → `Record a date` en `1st Revision Req`.
  - Camino 2: `Permit 1st Resubmitted` `is not blank` y `2nd Revision Req` `is blank` → `Record a date` en `2nd Revision Req`.
  - Así `Revision Stage` cambia solo y la vista muestra la revisión que toca.
- AU-23 `Alert | Permit Expiring` (recomendada; nueva).
  - Trigger: `When a date is reached`: 30 días antes de `Permit Expires`.
  - Conditions: `Permit Status` `is not one of` `4. Permit Closed`, `4. Permit Cancelled`, `8. Close - Permit Process`, `CANCELLED`.
  - Action: `Alert someone` > `Contacts in a cell`: `Permitting Team`, y la coordinación como persona fija. Hora: 9:00.
  - Fields: `Tracking Project`, `Agency`, `Permit #`, `Permit Expires`, `Project Name`.

## `MOT & Packages (Prototype)`

Reemplaza a VISTAS VK-35b. La persona de MOT y paquetes no sale de una columna de asignación (la vista va sin restricción por usuario), así que sus avisos van a personas fijas, con la cuenta con la que entra (`KMV_2.0.md` K2-85e).

- AU-30 `Auto | Package Request Date` (obligatoria). En la 1.0 la fecha la ponía la coordinadora al marcar la casilla; en la 2.0 esa columna no está en su vista.
  - Trigger: `When rows are added`.
  - Conditions: `Row Type` `is one of` `Package`.
  - Action: `Record a date` en `Prepare Packages Request`.
- AU-31 `Auto | MOT Request Date` (obligatoria). En la 1.0 también la ponía la coordinadora (9 de 9 en el historial).
  - Trigger: `When rows are added`.
  - Conditions: `Row Type` `is one of` `MOT`.
  - Action: `Record a date` en `Design MOT Request`.
- AU-32 `DV | New Package` (recomendada; puede ir como segunda acción de AU-30).
  - Action: `Alert someone` > la persona de MOT y paquetes, con la cuenta con la que entra (el historial 2026 muestra una cuenta personal, no la de la empresa: confirmar con el usuario).
  - Subject: `New Task: {{Tracking Project}} – {{Project Name}} – PACKAGE`.
  - Message: `You have a new task: "PACKAGE"`, más el enlace de la vista `MOT & PACKAGES`.
  - Fields: `Tracking Project`, `Linked Tracking`, `Row Type`, `Agency`, `Project Name`, `City`, `Permitting Team`.
- AU-33 `DV | New MOT` (recomendada; puede ir como segunda acción de AU-31).
  - Action: `Alert someone` > la persona de MOT y paquetes y el diseñador de MOT (en el historial 2026, quien llena `Design MOT QC` y pasa a `5. Design MOT Needs QC`; ya tiene correo en `Contact List`).
  - Subject: `New Task: {{Tracking Project}} – {{Project Name}} – MOT`.
  - Fields: los de AU-32.
- AU-34 `Alert | MOT Needs QC` (recomendada; nueva). En la 1.0 el diseñador de MOT pasa a `5. Design MOT Needs QC` y la persona de MOT completa.
  - Trigger: `When rows are added or changed` > `MOT Status` changes to `5. Design MOT Needs QC`.
  - Action: `Alert someone` > la persona de MOT y paquetes.
- AU-35 `Auto | Packages Completed` (opcional). En la 1.0 ese estado lo ponía a mano la persona de MOT; esto sólo le ahorra un paso.
  - Trigger: `When rows are added or changed` > `Prepare Packages Completed` changes.
  - Conditions: `Prepare Packages Completed` `is not blank`.
  - Action: `Change cell value`: `MOT Status` = `3. Packages Completed`.
- AU-36 `Alert | MOT Design Completed` (opcional; nueva).
  - Trigger: `MOT Status` changes to `5. Design MOT Completed`.
  - Action: `Alert someone` > la coordinación (la misma de AU-23), para seguir con el permiso de MOT.

## `Records Requests (Prototype)`

- AU-40 `DV | New Records Request` (obligatoria; viene de la maestra de la 1.0).
  - Trigger: `When rows are added or changed` > `Records Owner` changes.
  - Conditions: `Records Owner` `is not blank`.
  - Action: `Alert someone` > `Contacts in a cell`: `Records Owner`.
  - Subject: `New Task: {{Tracking Project}} – {{Project Name}} – {{Agency}}`.
  - Message: `You have a new task: "RECORDS REQUEST"`, más el enlace de la vista `RECORDS`.
  - Fields: `Tracking Project`, `Linked Tracking`, `Agency`, `Project Name`, `Project Address`, `City`, `County`, `Date Received`, `Request Type`.
- AU-41 `Auto | LT Records on status` (obligatoria; viene de la 1.0, "LT Records al cambiar Records Status").
  - Trigger: `When rows are added or changed` > `Records Status` changes.
  - Action: `Record a date` en `LT Records`.
- AU-42 `Auto | LT Records on number` (recomendada; viene de la 1.0, "LT Records al llenar Record ID"; hoy `Record ID` son `PRR #` y `Future Project #`).
  - Trigger: `When rows are added or changed` > `PRR #` changes (otro flujo igual para `Future Project #`).
  - Conditions: la columna `is not blank`.
  - Action: `Record a date` en `LT Records`.
- AU-43 `Alert | Records Reminder` (opcional; nueva).
  - Trigger: `When a date is reached`: 7 días después de `Record Request`.
  - Conditions: `Record Received` `is blank`; `Records Status` `is not one of` `Received`, `No records`.
  - Action: `Alert someone` > `Contacts in a cell`: `Records Owner` (mandar recordatorio a la agencia).

## `Billing (Prototype)`

Vienen de `Invoices (Piloto)` de la 1.0, que las tenía apagadas. `Invoice Status` (fórmula) vale `NOT INVOICED`, `GALP INVOICED`, `PM APPROVED`, `SENT TO CUSTOMER` o `PAID`.

- AU-50 `Alert | Ready to send invoice` (recomendada).
  - Trigger: `When rows are added or changed` > `PM Approval Invoice Date` changes.
  - Conditions: `PM Approval Invoice Date` `is not blank`; `Invoice Sent` `is blank`.
  - Action: `Alert someone` > la persona de facturación (la define el usuario; no aparece en el historial revisado).
  - Fields: `Tracking Project`, `Customer`, `Project Name`, `Purchase Orden`, `Permit #`, `Total Footage`.
- AU-51 `Alert | Sent without payment (weekly)` (recomendada).
  - Trigger: `When a date is reached` con repetición semanal (por ejemplo, los lunes).
  - Conditions: `Invoice Status` `is one of` `SENT TO CUSTOMER`.
  - Action: `Alert someone` > la persona de facturación (una lista con todas las filas pendientes).
  - Fields: `Tracking Project`, `Customer`, `Invoice Sent`, `Invoice # Days`.

- AU-52 (aviso del servicio, no automatización; 2026-11-19 18:59): cuando facturación corrige el metraje en `Billing`, el servicio lo lleva a la maestra y manda la fila por correo con el valor anterior y el nuevo a quienes tengan `Footage Alerts` en `Contact List` (SPEC-B19 FH-05c). No crear en Smartsheet otra automatización para lo mismo: llegarían dos correos. Las columnas de metraje de `Billing` ya no están bloqueadas. Desde el 2026-11-22 (SPEC-B19 FH-05d) el correo va también a los diseñadores del proyecto, además de `Footage Alerts` (el ingeniero y la persona de avisos de metraje que indicó el usuario (distinta de la coordinadora; su correo se tomó de los contactos de la cuenta y se completó en `Contact List`)).

## `Design Tickets (Prototype)` (sólo si la hoja se queda, `KMV_2.0.md` K2-87)

- AU-60 `DV | New Design Ticket` (obligatoria si la hoja se queda).
  - Trigger: `When rows are added or changed` > `DT Owner` changes.
  - Conditions: `DT Owner` `is not blank`.
  - Action: `Alert someone` > `Contacts in a cell`: `DT Owner`.
  - Subject: `New Task: {{Tracking Project}} – {{Project Name}} – DESIGN TICKET`.
  - Message: `You have a new task: "DESIGN TICKET"`, más el enlace de la vista `DESIGN TICKETS`.
  - Fields: `Tracking Project`, `Linked Tracking`, `Customer`, `Project Name`, `Project Address`, `City`, `County`, `Date Received`, `Designers`.

## Avance

- AU-80 (2026-11-18 16:06, comprobado con el conector de Smartsheet, `get_workflows`): la maestra tiene 10 flujos, todos apagados para probarlos de a uno: AU-10, AU-11, AU-12, AU-13, AU-14, AU-15 (`AUTO | QC ALERT` y `Auto | QC IN date`), AU-16 y las viejas AU-04 y AU-05.
- AU-81: falta en la maestra: los enlaces de las vistas de la 2.0 (`DESIGN` en AU-12 y AU-13; clientes en AU-14, vista que aún no existe); a quién va QC (AU-15 y AU-16 avisan hoy a una sola persona fija) y si se suma la coordinación a AU-16; correos de los diseñadores en `Contact List` (K2-89).
- AU-83 (2026-11-18 16:25, comprobado con `get_workflows`): `Permits (Prototype)` tiene AU-20, AU-21, AU-22 y AU-23, todos apagados. Falta el enlace de la vista `PERMITS TEAM` en AU-20.
- AU-81b (2026-11-18, decisión del usuario): los flujos los crea una sola sesión (la que armó la maestra, con el conector de Smartsheet) para que no queden duplicados ni lleguen dos correos por aviso; esta sesión sólo los comprueba con `get_workflows` y documenta.
- AU-82: siguiente: hojas de equipo, de a una (`Permits`, `MOT & Packages`, Records, `Billing`; `Design Tickets` si se queda). Recién cuando existan AU-20 y AU-40 se borran de la maestra AU-04 y AU-05 (borrar no tiene vuelta atrás).
- AU-84 (2026-11-22 21:50, pedido del usuario: agregar las que faltan y dejar apagado lo de la 2.0; creadas con el conector de Smartsheet después de comprobar con `get_workflows` que no existían, así que no hay duplicados): todas se crearon apagadas.
  - `MOT & Packages` (7): `Auto | Package Request Date` (AU-30) y `Auto | MOT Request Date` (AU-31), que además exigen la fecha vacía; `DV | New Package` (AU-32), `DV | New MOT` (AU-33) y `Alert | MOT Needs QC` (AU-34), con el enlace a `PROJECT KMV 2.0 - MOT & PACKAGES`; `Auto | Packages Completed` (AU-35, sólo filas `Package`); `Alert | MOT Design Completed` (AU-36).
  - Records (5): `DV | New Records Request` (AU-40, enlace a `PROJECT KMV 2.0 - RECORDS`); `Auto | LT Records on status` (AU-41); AU-42 en dos flujos, `Auto | LT Records on PRR #` y `Auto | LT Records on Future Project #`; `Alert | Records Reminder` (AU-43, 7 días después de `Record Request` a las 9:00).
  - `Billing` (2): `Alert | Ready to send invoice` (AU-50) y `Alert | Sent without payment (weekly)` (AU-51, lunes 9:00, `Invoice Status` = `SENT TO CUSTOMER`), con el enlace a `PROJECT KMV 2.0 - BILLING`.
  - `Design Tickets` (1): `DV | New Design Ticket` (AU-60), enlace a `PROJECT KMV 2.0 - DESIGN TICKETS`.
  - Enlaces corregidos: AU-12 y AU-13 a `PROJECT KMV 2.0 - DESIGN`; AU-14 a `PROJECT KMV 2.0 - CUSTOMERS`; AU-20 a `PROJECT KMV 2.0 - PERMITS TEAM`. Ningún flujo de la 2.0 enlaza ya a vistas de la 1.0.
  - Destinatario provisional (la cuenta dueña, como AU-15 y AU-16) en AU-32, AU-33, AU-34, AU-50 y AU-51: falta que el usuario diga quién es la persona de MOT y paquetes (con la cuenta con la que entra, K2-85e), el diseñador de MOT y la persona de facturación. AU-36 va a la coordinación, la misma persona fija de AU-23.
  - Antes de encender: revisar en cada hoja nueva `Automation permissions` = `Unrestricted` (AU-00j; sólo se ve en la pantalla) y probar de a una (AU-95). AU-04 y AU-05 siguen en la maestra, apagadas; borrarlas queda para cuando el usuario lo diga (AU-82).
- AU-85 (2026-11-22 21:50, pedido del usuario: apagar los avisos de lo que ya no se usa en Pruebas, sin tocar `8. Others`): 18 avisos activos apagados en hojas de Pruebas fuera de la 2.0: `Tareas (Piloto)` (3), `Solicitudes de Records (Piloto)` (1), `PROJECT KMV` (4), `PROJECT KMV 1.0.0` (4), las copias de Crown Castle y de Blue Stream (2 y 2) y la hoja de simulación de Crown Castle (2). Releído: 0 avisos activos en las 36 hojas de Pruebas. Las tres automatizaciones de `8. Others - Engineering Plan 2026` (producción) siguen como estaban.
- AU-86 (2026-11-22, decisión del usuario): por ahora todos los avisos de `MOT & Packages` (AU-32, AU-33, AU-34 y AU-36) van sólo a la persona de MOT y paquetes, con su correo de empresa de `Contact List`; AU-36 deja de ir a la coordinación y AU-33 no suma al diseñador de MOT. Comprobado por API: un destinatario en cada uno, todos apagados. El usuario confirma que ya revisó `Automation permissions` = `Unrestricted` en las hojas de la 2.0 (AU-00j). Sigue provisional la persona de facturación (AU-50, AU-51).
- AU-87 (2026-11-22, decisiones del usuario): las alertas son para el ingeniero (el jefe), que debe saber directamente si un proyecto pasa más de 1 día en QC: `Alert | QC overdue` pasó de 2 días a 1 y, como `AUTO | QC ALERT` y las dos de `Billing`, va al ingeniero (su correo de `Contact List` es el de la cuenta dueña, así que deja de ser provisional). En `MOT & Packages` los únicos avisos son los de asignación (AU-32, AU-33). Lo demás que se creó sin pedirse (AU-21, AU-22, AU-23, AU-34, AU-35, AU-36, AU-43) queda apagado como idea. Lista completa y para qué sirve cada una: `AUTOMATIZACIONES_2.0_RESUMEN.md`.

## Orden sugerido

- AU-90: obligatorias primero: AU-12, AU-13, AU-20, AU-30, AU-31, AU-40, AU-41 (y AU-60 si `Design Tickets` se queda); ajustar AU-10 y AU-11; borrar de la maestra las viejas de Records y permisos (AU-04, AU-05).
- AU-91: después las recomendadas: AU-15, AU-21, AU-23, AU-32, AU-33, AU-34, AU-42, AU-50, AU-51.
- AU-92: AU-14 (`Client | Status Update`) al pasar a producción, o antes con un cliente de prueba.
- AU-93: las opcionales según haga falta: AU-16, AU-22, AU-35, AU-36, AU-43.

## Cómo probar

- AU-95: activar una a la vez y probar con filas de prueba del prototipo, con el backend encendido. Por ejemplo, un proyecto nuevo con diseñador y `Permitting Team`, y un permiso con `Agency`. En un minuto debe llegar `DV | New Project` con el ID (AU-13); en menos de un minuto más, `DV | New Task Permitting Team` desde `Permits` (AU-20).
- AU-96: una reasignación: cambiar `Permitting Team` del proyecto en la maestra; el servicio lo copia a `Permits` y llega un aviso por cada permiso del proyecto (los que no tienen otra persona propia), sólo a la persona nueva y ninguno desde la maestra.
- AU-97: mientras `Contact List` no esté completa (K2-89), sólo reciben avisos las personas que ya tienen correo en las columnas.

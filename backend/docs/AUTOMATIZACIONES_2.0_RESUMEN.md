# Automatizaciones de la KMV 2.0: lista y para qué sirve cada una (AR-xx)

Estado 2026-12-02. Las 28 automatizaciones de las 6 hojas de la carpeta `PROJECT KMV 2.0 - Prototype` (Pruebas), todas encendidas desde el 2026-12-01 a pedido del usuario: 18 avisos por correo y 10 que sólo llenan datos. Comprobado con el conector el 2026-12-01 (`AUTOMATIZACIONES_KMV_2.0.md` AU-88b) y por API, sólo lectura, el 2026-12-02 (los 18 avisos encendidos, cada uno con el enlace a la vista de quien lo recibe). La guía con el detalle y el porqué de cada una es `AUTOMATIZACIONES_KMV_2.0.md` (AU-xx); aquí va el resumen para usar y decidir. Sin nombres de personas: se nombran por su rol.

## Cómo se agrupan

- AR-00: avisos de asignación (`DV | ...`): le llegan a quien recibe un trabajo, con el enlace a su vista. En las hojas de equipo la fila la crea el servicio cuando la coordinadora asigna en la maestra, así que el aviso sale en cuanto la coordinadora asigna (alrededor de un minuto).
- AR-01: alertas para el ingeniero (`Alert | ...` y `AUTO | QC ALERT`): el ingeniero es el jefe y se entera directamente de QC pendiente o demorado y de lo que está listo para facturar o sin cobrar (decisión del usuario, 2026-11-22). Las de QC le llegan también a la coordinación de diseño.
- AR-02: automáticas sin correo (`Auto | ...`): ponen un valor o una fecha para que nadie tenga que acordarse.
- AR-03: las que eran ideas el 2026-11-22 (AR-31 a AR-33, AR-44 a AR-46, AR-63) también están encendidas desde el 2026-12-01, a pedido del usuario ("si faltan activar automatizaciones, actívalas").
- AR-04: en `MOT & Packages` la decisión del 2026-11-22 era que los únicos avisos fueran los de asignación (AR-40, AR-41), a la persona de MOT y paquetes. El 2026-12-01 se encendieron también AR-44 y AR-46: si sigue valiendo esa decisión, hay que apagarlas.
- AR-05: los avisos llegan también a correos personales porque las automatizaciones están en `Unrestricted` (revisado por el usuario, AU-00j).

## Maestra `PROJECT KMV 2.0 (Prototype)` (9)

- AR-10 `DV | New Project` (AU-12): cuando cambia `Designers` en un proyecto `KMV-P` o `KMV-Miscellaneous` que ya tiene ID, avisa a los diseñadores con el enlace a `PROJECT KMV 2.0 - DESIGN`.
- AR-11 `DV | New Project (ID assigned)` (AU-13): el mismo aviso cuando el proyecto se creó con diseñador antes de tener ID; sale cuando llega el ID.
- AR-12 `AUTO | QC ALERT` (AU-15): cuando `Project Status` pasa a `2. Design Needs QC`, avisa al ingeniero y a la coordinación de diseño, con el enlace a `PROJECT KMV 2.0 - DESIGN COORDINATION`.
- AR-13 `Alert | QC overdue` (AU-16): a las 9:00, si pasó más de 1 día desde `QC IN` y `QC OUT` sigue vacío, avisa al ingeniero con el enlace a `DESIGN COORDINATION`.
- AR-14 `Auto | QC IN date` (AU-15): con el mismo disparador que AR-12, pone la fecha en `QC IN` si está vacía; de ahí cuentan AR-13 y `QC # Days`. No es un duplicado de AR-12: una avisa y la otra pone la fecha.
- AR-15 `Auto | Default Engineer` (AU-10): al crear un proyecto sin `Engineer`, pone al ingeniero por defecto.
- AR-16 `Auto | Default Surveyor` (AU-11): lo mismo con `Surveyor`.
- AR-17 `Client | Status Update` (AU-14): cuando `Project Status` cambia a uno de los 21 estados de cara al cliente y hay `Client Access`, le escribe al cliente con el estado y el enlace a `PROJECT KMV 2.0 - CUSTOMERS`. Pensada para producción; encendida desde el 2026-12-01 por decisión del usuario. Con los datos de prueba le escribe a los contactos de `CC-Crown Castle` y `BS-Blue Stream` en `Customer List`, que hoy son cuentas internas de la empresa (AU-88b).
- AR-18: borradas las viejas de la maestra `DV | New Records Request` y `DV | New Task Permitting Team` (AU-04, AU-05), reemplazadas por AR-60 y AR-30.
- AR-19 `DV | Project Needs Designer` (AU-17): cuando el servicio pone el ID a un proyecto sin `Designers`, avisa a la coordinación de diseño con el enlace a `DESIGN COORDINATION`, donde asigna al diseñador; después AR-10 le avisa al diseñador (K2-108).

## `Permits (Prototype)` (4)

- AR-30 `DV | New Task Permitting Team` (AU-20): cuando se asigna o cambia `Permitting Team` en un permiso, avisa a esa persona con el enlace a `PROJECT KMV 2.0 - PERMITS TEAM`.
- AR-31 `Alert | Permit Needs Revision` (AU-21): cuando `Permit Status` pasa a `4. Permit Needs Revision`, avisa a los diseñadores con el enlace a `DESIGN`.
- AR-32 `Auto | Revision Request Date` (AU-22): con el mismo disparador, pone la fecha en `1st Revision Req` o, si ya hubo reenvío, en `2nd Revision Req`; así la vista muestra sola la revisión que toca.
- AR-33 `Alert | Permit Expiring` (AU-23): 30 días antes de `Permit Expires`, si el permiso no está cerrado, avisa a `Permitting Team` (enlace a `PERMITS TEAM`) y a la coordinadora (enlace a `PERMITS`).

## `MOT & Packages (Prototype)` (7)

- AR-40 `DV | New Package` (AU-32): cuando la coordinadora pide un paquete (llega la fila `Package`), avisa a la persona de MOT y paquetes con el enlace a `PROJECT KMV 2.0 - MOT & PACKAGES`.
- AR-41 `DV | New MOT` (AU-33): lo mismo cuando llega una fila `MOT`.
- AR-42 `Auto | Package Request Date` (AU-30): pone la fecha en `Prepare Packages Request` al llegar la fila `Package` (en la 1.0 la ponía la coordinadora a mano).
- AR-43 `Auto | MOT Request Date` (AU-31): pone la fecha en `Design MOT Request` al llegar la fila `MOT`.
- AR-44 `Alert | MOT Needs QC` (AU-34): aviso a la persona de MOT y paquetes cuando `MOT Status` pasa a `5. Design MOT Needs QC` (ver AR-04).
- AR-45 `Auto | Packages Completed` (AU-35): al llenar `Prepare Packages Completed`, pone `MOT Status` en `3. Packages Completed`.
- AR-46 `Alert | MOT Design Completed` (AU-36): aviso cuando `MOT Status` pasa a `5. Design MOT Completed`. Se pensó para la coordinación, que sigue con el permiso de MOT; hoy le llega a la persona de MOT y paquetes. A quién va lo decide el usuario (K2-107; ver AR-04).

## `Records Requests (Prototype)` (5)

- AR-60 `DV | New Records Request` (AU-40): cuando se asigna o cambia `Records Owner`, avisa a esa persona con el enlace a `PROJECT KMV 2.0 - RECORDS`.
- AR-61 `Auto | LT Records on status` (AU-41): cada vez que cambia `Records Status`, pone la fecha en `LT Records` (viene de la 1.0).
- AR-62 `Auto | LT Records on PRR #` y `Auto | LT Records on Future Project #` (AU-42): al llenar el número, ponen la fecha en `LT Records` (viene de la 1.0).
- AR-63 `Alert | Records Reminder` (AU-43): 7 días después de `Record Request`, si no llegó nada, avisa a `Records Owner` para recordarle a la agencia.

## `Billing (Prototype)` (2)

- AR-70 `Alert | Ready to send invoice` (AU-50): cuando se llena `PM Approval Invoice Date` y la factura no se envió, avisa al ingeniero con el enlace a `PROJECT KMV 2.0 - BILLING`.
- AR-71 `Alert | Sent without payment (weekly)` (AU-51): los lunes a las 9:00, manda al ingeniero la lista de facturas enviadas al cliente y todavía sin pagar.

## `Design Tickets (Prototype)` (1)

- AR-80 `DV | New Design Ticket` (AU-60): cuando se asigna o cambia `DT Owner` en un proyecto, avisa a esa persona con el enlace a `PROJECT KMV 2.0 - DESIGN TICKETS`.

## Aviso del servicio (no es automatización de Smartsheet)

- AR-85 aviso de cambio de metraje (SPEC-B19 FH-05c, FH-05d): cuando facturación corrige `Total Footage`, `UG`, `UG + Profile`, `ISP` o `Aerial` en `Billing`, el servicio lleva el valor a la maestra y manda la fila con el valor anterior y el nuevo al diseñador del proyecto (`Designers`), al ingeniero y a la persona de avisos de metraje que indicó el usuario (`Footage Alerts` en `Contact List`). Lo manda el servicio, así que no hay que crear una automatización para lo mismo (llegarían dos correos).

## Antes de usarlas con gente real

- AR-90: compartir las vistas. El 2026-12-01 casi todas las tenía sólo el dueño (`PROJECTS`, `PERMITS`, `DESIGN COORDINATION`, `DESIGN`, `PERMITS TEAM`, `BILLING` y `DESIGN TICKETS`): quien recibe un aviso con el enlace a una vista que no tiene compartida no la puede abrir (AU-88b). El 2026-12-15 ya estaban compartidas `DESIGN` (grupo `DV Designers`) y `PERMITS TEAM` (grupo `DV Permit Team`). El 2026-12-16 el usuario borró las demás vistas: 14 avisos encendidos quedaron con el enlace a una vista borrada (AU-88c).
- AR-91: con todas encendidas, los avisos por celda de contacto les llegan a las personas reales asignadas en las filas de prueba (diseñadores, equipo de permisos, `Records Owner`, `DT Owner`), y AR-17 a las cuentas internas de `Client Access`. Para probar sin escribirle a nadie más, asignar sólo al usuario en las filas de prueba o apagar los avisos que no se estén probando.
- AR-92: los avisos de asignación dependen de que cada persona tenga correo en `Contact List` (K2-89).
- AR-93: para apagar o encender una: el conector de Smartsheet (`disable_workflow`, `enable_workflow`) o, en la hoja, `Automation` > `Manage workflows`.

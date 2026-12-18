# KMV 2.0: estado actual

Versión vigente desde el 2026-11-16. Este documento es la fuente única del estado de la 2.0: qué hojas hay, qué hace cada quien, qué hace el servicio, qué falta y qué opino. Para el detalle de cada regla: SPEC-B18 (Records), SPEC-B19 (Billing), SPEC-B20 (hojas de proceso), SPEC-ID01 ID-51 a ID-54 (IDs, en `servicios/ids/SPEC.md`). Cómo armar las vistas: `VISTAS_KMV_2.0.md`. El historial de cómo se llegó aquí está en `REQUERIMIENTOS.md` PEN-54; la 1.0.0, en `HOJA_PROJECT_KMV.md` (ya no la procesa el servicio).

## La idea

- K2-01: la fila madre es el proyecto (datos, diseño, metraje y asignaciones); cada hija es un trámite según su `Type of Project`, y el trabajo de cada trámite vive en la hoja de su equipo. La coordinadora sólo crea filas en la maestra, desde vistas; cada equipo trabaja en su hoja, desde su vista; el servicio numera, indenta, copia y resume. Nadie escribe lo mismo dos veces.
- K2-02: Smartsheet sigue siendo la fuente de verdad (ADR-B15). Lo que se puede calcular con fórmulas lo calcula Smartsheet; el servicio sólo hace lo que Smartsheet no puede: numerar, mover filas bajo su proyecto y mantener filas en otras hojas.

## Hojas

Carpeta `Pruebas/Producto/PROJECT KMV 2.0 - Prototype` (prototipo; todo en Pruebas).

- K2-03: `PROJECT KMV 2.0 (Prototype)` (`1979884168761220`): maestra, 79 columnas, unas 6 329 filas por año (2026 proyecta unas 4 230: 67 %). Decir siempre cuántas columnas tiene tras cualquier cambio.
- K2-04: `Permits (Prototype)` (`3435959686483844`, 44 columnas): una fila por hija `KMV-Permit` o `KMV-Line` y por proyecto `KMV-Miscellaneous` (HP-16).
- K2-05: `MOT & Packages (Prototype)` (`2866571577085828`, 34): filas `MOT` (hijas `KMV-MOT`) y `Package` (madres con `Prepare Packages` y, desde HP-18, hijas con su propio paquete).
- K2-06: `Records Requests (Prototype)` (`3471473697312644`, 23): una fila por pedido de Records.
- K2-07: `Billing (Prototype)` (`4630718656499588`, 43): una fila por cada fila de la maestra con ID. `Type of Project` y `Project Status` son listas desplegables bloqueadas con las opciones de la maestra (2026-11-22, para el formato condicional, VISTAS VK-64).
- K2-08: `Design Tickets (Prototype)` (`263146012102532`, 14): una fila por proyecto con `DT Owner`; se queda (K2-87). `Project Status` es lista desplegable bloqueada, como en `Billing`.
- K2-09: todas las hojas hijas llevan `Linked Tracking` (copiada del proyecto, HP-17) y `Master Row` oculta (el vínculo con su fila de la maestra). En `Billing` y `Permits` la columna principal es `Primary` (fórmula con el ID) y `Tracking Project` es una columna normal, para que los reportes de varias hojas ordenen e intercalen por ID.

## IDs

- K2-10: formato `KMV-AA-NNNN` (`KMV-26-0001`): un contador por año, sin cliente; el cliente sigue siendo obligatorio para numerar. Una fila nueva muestra `Pending ID` y en un minuto recibe su número.
- K2-11: las hijas heredan el ID de su madre, aunque tengan otro cliente.
- K2-12: un trámite creado desde una vista queda de primer nivel: no gasta número; con `Parent Project` el servicio lo mueve bajo su proyecto y le da el ID de la madre.
- K2-13: `Parent Project` lista exactamente los proyectos actuales (los más nuevos primero); `Linked Tracking` suma los nuevos y conserva los de años anteriores. Las mantiene el servicio.

## Qué hace la coordinadora

- K2-20: proyecto (vista `PROJECTS`): `Type of Project` (`KMV-P` diseño o `KMV-Miscellaneous` permisos), `Customer`, `Date Received`, `Project Name`; asigna `Designers` y `Permitting Team`.
- K2-21: trámite (vista `PERMITS`): `Type of Project` (`KMV-Permit`, `KMV-Line` o `KMV-MOT`), `Parent Project`, `Agency`; `Permitting Team` si no es el del proyecto. Sin `Agency` el trámite no pasa a la hoja del equipo; si no requiere permiso nace en `NO PERMIT REQUIRED` y tampoco pasa.
- K2-22: Records: `Records Needed` o `Records Owner` en la fila del trámite (Records siempre se pide a una agencia).
- K2-23: paquetes: `Prepare Packages` en el proyecto. Design Ticket: `DT Owner` en el proyecto.
- K2-24: cancelar: `CANCELLED` en la fila; nunca se borra. Se cancela también en la hoja del equipo.
- K2-24b: notas: siempre como conversación de la fila (`Comments` en la vista); nadie escribe en `Obs`, que el servicio llena con esas conversaciones (SPEC-B17) y queda bloqueada.
- K2-25: crea unas 2 filas por proyecto (en promedio 1,5 trámites); nunca crea filas en las otras hojas.

## Qué hace el servicio

- K2-30: IDs cada minuto; las hojas cada 30 segundos, en este orden: herencia, Records, `Billing`, metraje (FH-05c), `Permits`, `MOT & Packages`, `Design Tickets`, listas de proyectos y listas de asignación (K2-89).
- K2-31: herencia: una hija completa sus celdas vacías con las de su proyecto (`Customer`, `Project Name`, dirección, ciudad, condado, `CC System`, fechas, `LT`); nunca reemplaza.
- K2-32: `Permits` y `MOT & Packages`: fila cuando la hija tiene tipo, ID y `Agency` y no está cerrada; contexto del proyecto copiado y bloqueado (lo vacío en la hija se toma del proyecto); el estado del equipo (`Permit Status`, `MOT Status`) vuelve como `Project Status` de la hija, junto con `Permit #`, `Permit Approved`, `Permit Expires`, `Permit Fee`, `Custom MOT`, `TYPICAL MOT`; `CANCELLED` en la maestra se impone.
- K2-32b: los proyectos `KMV-Miscellaneous` también tienen fila en `Permits`; a la madre vuelven `Permit #`, `Permit Approved`, `Permit Expires` y `Permit Fee`, no el estado (HP-16). `Linked Tracking` va copiada en todas las hojas de equipo (HP-17).
- K2-33: Records: fila con `Records Needed` o `Records Owner` y `Agency`.
- K2-34: `Billing`: fila para toda fila con ID; metraje y cantidades copiados y bloqueados (los llena diseño en la maestra, facturación sólo los ve); `Invoice Status` vuelve a la maestra.
- K2-35: `Design Tickets`: fila al asignar `DT Owner`; `Design Ticket` y `Mile Post` vuelven a la maestra.
- K2-36: `Obs`: copia las conversaciones de cada fila de la maestra a su `Obs` (SPEC-B17, `APP_OBS_SYNC_ENABLED`).

## Qué calcula Smartsheet solo

- K2-40: `Tracking Project`, `Phase`, `Closed`, `Client Access`, los días (`... # Days`) y `Control Linked Tracking` (oculta) en la maestra.
- K2-41: `Records Status` en la maestra: por proyecto, `Received`, `No records` o `Pending (n/m received)`, leyendo la hoja de Records (tarda 15 a 30 segundos). Desde el 2026-11-24 muestra `Complete` cuando todos los pedidos del proyecto tienen `Record Box` marcado (todo hecho), para que diseño lo vea en su vista (SPEC-B18 RH-03d).
- K2-42: `Revision Stage` en `Permits`: `No revision`, `1st Revision` o `2nd Revision`, para mostrar cada revisión sólo cuando hace falta.

## Columnas de la maestra 2.0 (79)

- K2-50: identificación: `Primary` (fórmula `KMV-P`), `Type of Project`, `Tracking Project`, `Linked Tracking`, `Parent Project`.
- K2-51: proyecto: `Priority`, `CC System`, `Task`, `Project Name`, `Project Address`, `City`, `County`, `Customer`, `Client Access`, `Date Received`, `Project Status`, `Phase`, `Closed`, `LT`, `Process # Days`.
- K2-52: diseño: `Drawing Due Date`, `Project # Days`, `QC IN`, `QC OUT`, `QC # Days`, `Survey Completed`, `Survey Check`, `Design Completed`, `PM Approval Date`, `PM Approval Days`, `Design Completed Days`, metraje (`Total Footage`, `UG`, `UG + Profile`, `ISP`, `Aerial`), `Sonde Request`, `Sonde Received`, `Sonde # Days`, `Asbuilt received - Bore Log`, `As-Built Complete Date`, `As-built # Days`.
- K2-53: asignación y pedidos: `Designers`, `Permitting Team`, `Surveyor`, `Engineer`, `Construction Manager`, `Contractor`, `Agency`, `Records Needed`, `Records Owner`, `DT Owner`, `Prepare Packages`, `Stamp & Seal`, `Stamp And Signatures #`.
- K2-54: cantidades: `Custom MOT`, `TYPICAL MOT`, `Survey Certified`, `Additional Site Survey`, `Tone Locating`, `Sonde FTG`, `GPR`.
- K2-55: resúmenes que escribe el servicio o una fórmula (bloqueados): `Permit #`, `Permit Approved`, `Permit Expires`, `Permit Fee`, `Design Ticket`, `Mile Post`, `Invoice Status`, `Records Status`, `Obs`.
- K2-56: técnicas y de sistema (ocultas o no se muestran): `Customer Code`, `Year`, `Row Order`, `Stable Tracking Project`, `Row Level`, `Control Linked Tracking`, `Modified`, `Modified By`.

## Reportes y vistas

- K2-60: regla (2026-11-17 15:27, decisión del usuario): todas las vistas van directo sobre su hoja; ninguna usa reporte. Las hojas de equipo ya traen copiados los datos del proyecto. Lista y configuración en `VISTAS_KMV_2.0.md` (VK-00a a VK-00h).
- K2-61: el equipo de permisos tiene una sola vista, `PERMITS TEAM` sobre `Permits`: sus permisos, líneas y proyectos `KMV-Miscellaneous` (HP-16).
- K2-62: filtros compartidos de la maestra (los crea el usuario en la hoja): `Projects` y `Permits`.
- K2-63: los reportes de la carpeta `Reports` (`5430691564414852`) ya no se usan para las vistas; quedan de consulta o se pueden borrar. La API no edita reportes existentes. Resuelto el 2026-11-25 (K2-104): se borraron todos menos `KMV 2.0 | Design Projects`.

## Configuración

- K2-70: `backend/.env` apunta a la 2.0: `IDS_MASTER_SHEET_ID=1979884168761220`, `IDS_PROJECT_FORMAT=year`, `IDS_PROJECT_OPTIONS_ENABLED`, `APP_INHERIT_ENABLED`, hojas de Records, Billing, `Permits`, `MOT & Packages` y `Design Tickets` activas, catálogo `Project List` sin sincronizar. Lista completa en SPEC-B20 HP-10 y `.env.example`.
- K2-71: volver a la 1.0.0: los valores anteriores están comentados al final del `.env`; la maestra 1.0.0 no tiene metraje (habría que recrearlo o revertir SPEC-B19 FH-05b).
- K2-72: un cambio de código o de `.env` exige reiniciar el backend (sin `--reload` no carga cambios). Nunca correr una pasada manual con el backend encendido: dos procesos a la vez pueden duplicar filas. Desde el 2026-11-24 el servicio corre en Railway (K2-98): un cambio de código llega con el push, que lo redespliega solo; uno de configuración, con `servicios/despliegue/variables_railway.py` y un redespliegue (`DESPLIEGUE_RAILWAY.md` RW-10 a RW-12). En el equipo Linux el procesador queda apagado (`IDS_MONITOR_ENABLED=false`).

## Pendientes, en orden

- K2-80: hecho (2026-11-17 15:44): backend reiniciado con el último código; vistas `PROJECTS`, `PERMITS` y `PERMITS TEAM` armadas por el usuario (VISTAS VK-00t).
- K2-81: hecho (2026-11-17 15:48): filtros compartidos `Projects` y `Permits` en la maestra; elegidos en `PROJECTS` y `PERMITS` (comprobado en la configuración de las vistas el 2026-11-22).
- K2-82: filtros compartidos `Projects` y `Permits` en la maestra; armar las vistas (guía `VISTAS_KMV_2.0.md`). Avance 2026-11-22: vistas revisadas con Playwright; corregidos `Field Logic` de Records, `Permit Status` y `KMV-Miscellaneous` en `PERMITS TEAM` y obligatorios en `PROJECTS` y `PERMITS`; lo que falta, en VISTAS VK-00t4. Avance 2026-11-22 21:50: vistas renombradas, paneles y tablas de `PROJECTS`, `PERMITS`, `PERMITS TEAM` y `RECORDS` como la guía, y vistas nuevas `BILLING`, `DESIGN TICKETS` y `CUSTOMERS` (VISTAS VK-00t5); falta `Sharing`.
- K2-83: hecho (2026-11-22): formato condicional con los colores de la maestra en `Permits`, `MOT & Packages`, `Records Requests`, `Billing` y `Design Tickets`, `CANCELLED` incluido (gris y tachado); detalle en VISTAS VK-60 a VK-65.
- K2-84: probar el flujo completo con las vistas: proyecto, trámite con `Parent Project` y `Agency`, estado del equipo de vuelta, cancelación.
- K2-85: código: mover la fila a la otra hoja cuando cambia el tipo (SPEC-B20 HP-08), la única regla decidida que falta. Hallazgo (2026-11-30, revisado en `childsheets/rules.py` `plan`): hoy, si un trámite pasa de `KMV-Permit` o `KMV-Line` a `KMV-MOT` (o al revés), su fila de equipo vieja sigue unida a él y el servicio crea otra en la hoja nueva; las dos devuelven su estado a la misma fila de la maestra, que salta de uno al otro en cada pasada, y lo trabajado en la fila vieja no pasa a la nueva. Mientras tanto, regla de uso: si el tipo estaba mal, cancelar el trámite (`CANCELLED`) y crear uno nuevo con el tipo correcto; no cambiar el tipo (mapa MP-92c). Opciones: (1) protección chica: la fila de la hoja equivocada deja de devolver datos y el servicio avisa en el registro; (2) mover la fila con sus datos, como dice HP-08; (3) sólo la regla de uso. Decisión del usuario (2026-11-30): queda pendiente.
- K2-85b (2026-11-17 15:28, hallazgo; hecho y en Railway desde el 2026-11-24, sólo `Permits`; el usuario: no se puede perder nada): `Obs` sólo junta las conversaciones de la maestra (SPEC-B17, `pilot.SHEETS`). Lo que un equipo comenta en su hoja (`Permits`, `MOT & Packages`, Records, `Billing`, `Design Tickets`) queda en esa fila, no se pierde, pero no llega al `Obs` de su fila en la maestra. Pasa igual con vistas sobre hoja o sobre reporte (el comentario se guarda en la fila de origen). Arreglo en el servicio: juntar también los comentarios de las hojas de equipo en el `Obs` de su fila de la maestra, por `Master Row`. Hasta entonces, la vista sobre la hoja no pierde nada frente al reporte. Alcance decidido por el usuario (2026-11-24): sólo las conversaciones de las filas de `Permits` (el chat de cada permiso) pasan al `Obs` de su fila en la maestra, porque `Obs` es lo que ve el cliente en `PROJECT KMV 2.0 - CUSTOMERS`; lo que se comenta en `MOT & Packages`, Records, `Billing` y `Design Tickets` se queda en su hoja. Consecuencia: lo que el equipo de permisos escriba como comentario lo verá el cliente. Hecho en código (2026-11-24 17:05, SPEC-B17 OB-17): el chat de cada fila de `Permits` pasa al `Obs` de la fila de la maestra que indica su `Master Row`, junto con lo que se comente en la maestra; `#internal` sigue sin pasar. Se enciende con `APP_OBS_MIRRORS_ENABLED=true` (en `backend/.env` y en Railway). Corre en Railway desde el 2026-11-24 17:53 y se probó en vivo a las 18:31: un comentario en la fila de un permiso en `Permits` llegó al `Obs` de su fila de la maestra en unos 3 minutos (`DESPLIEGUE_RAILWAY.md` RW-08).
- K2-85c (2026-11-17 16:27, corregido a las 18:21 con el historial de las 35 filas del reporte personal de la persona de MOT y de 17 madres con paquetes de distintos `Permitting Team`; sólo GET): `Prepare Packages` y `Prepare Packages Request` las pone la coordinadora (a veces la persona de permisos); `Design MOT Request` y `5. Design MOT Process`, la coordinadora; `Design MOT QC` y `5. Design MOT Needs QC`, el diseñador de MOT; `Prepare Packages QC` y `Completed`, `Design MOT Completed`, `Custom MOT`, `TYPICAL MOT` y los estados `3. Packages Completed` y `5. Design MOT Completed`, una sola cuenta personal sin nombre en Smartsheet (por lo que llena, la persona de MOT y paquetes). No es una automatización, como se creyó a las 16:27: teclea cantidades como 9, 4 o 2. Esa cuenta completó los paquetes de 15 de 17 proyectos, fuera quien fuera su `Permitting Team`; la persona de MOT figura en `Permitting Team` en sólo 73 de unas 390 madres con paquetes, y en 136 de 152 hijas `KMV-MOT`. Paquetes y MOT ya iban en filas distintas en la 1.0 (madre e hija `KMV-MOT`): ninguna fila de 2026 tiene los dos. Consecuencias: la vista `MOT & PACKAGES` va sin restricción por usuario y se comparte con la cuenta con la que entra esa persona (VISTAS VK-31, VK-35); paquete por permiso (SPEC-B20 HP-18). `Row Type` de `MOT & Packages` es lista (`MOT`, `Package`) para separar paneles; automatizaciones en VISTAS VK-35b.
- K2-85d (2026-11-17 18:21): en 2026, 8 diseños de MOT se hicieron sobre hijas `KMV-Permit` o `KMV-Line` y 3 sobre madres `KMV-MOT` (errores de carga, PEN-53). En la 2.0 un MOT es siempre su propia hija `KMV-MOT`: si un permiso también lleva MOT, se crea otra hija `KMV-MOT` con la misma agencia. Una madre `KMV-MOT` suelta queda en `PENDING_PROJECT` hasta elegir `Parent Project`.
- K2-85e (2026-11-17 18:21, por decidir con el usuario): 16 de las 35 filas del reporte personal de la persona de MOT son permisos donde figura en `Permitting Team` (`KMV-Permit` de Crown Castle; `Miscellaneous` y `Line` de Blue Stream), con cambios casi sólo de la coordinadora y de otras personas de permisos. En la 2.0 van a `Permits`: los ve en `PERMITS TEAM` si se le comparte. `Restrict view by current user` compara el correo de la cuenta con la que entra con el contacto de la columna: si entra con una cuenta personal y en `Permitting Team` está su correo de la empresa, no verá esas filas. Hay que usar la misma cuenta en los dos lados.
- K2-85f (2026-11-19 18:39, consulta del usuario sobre avisar cambios de metraje; historial 2026, sólo GET, 14 proyectos aprobados por el PM de Crown Castle y Blue Stream): el metraje lo carga y lo corrige hoy la persona de facturación, no diseño. Una sola cuenta personal, sin nombre en Smartsheet, hizo 14 de las 22 primeras cargas de `Total Footage`, `UG` y `Aerial` y las 8 correcciones; la coordinación, las otras 8 cargas. Esa misma cuenta llena `PM Approval Invoice Date` e `Invoice Completed (Galp)` en esas filas. En la 2.0 el metraje se llena en la maestra (SPEC-B19 FH-05b) y en `Billing` está bloqueado y copiado: si la persona de facturación lo cambia allí (como administradora), el servicio lo vuelve a poner desde la maestra en la siguiente pasada y el cambio se pierde. Smartsheet sólo pone en un aviso el valor actual de una celda, no el anterior. Decidido (2026-11-19 18:56, el usuario: la opción que no agrega columnas): metraje en las dos hojas; el servicio lleva la corrección de `Billing` a la maestra y avisa por correo con el valor anterior y el nuevo a quienes el usuario marque en `Contact List` con `Footage Alerts` (SPEC-B19 FH-05c). Prototipo: columnas de metraje de `Billing` desbloqueadas; `Footage Alerts` agregado a `Teams` y marcado al ingeniero (sigue inactivo, como todo el directorio); `APP_FOOTAGE_SYNC_ENABLED=true` en `.env` (rige al reiniciar el backend). Al día (2026-11-30): el servicio corre en Railway desde el 2026-11-24, así que no hay que reiniciar nada; `Footage Alerts` tiene personas activas (K2-97).
- K2-86: avisos y automatizaciones de la 2.0: guía `AUTOMATIZACIONES_KMV_2.0.md` (AU-xx, 2026-11-18 15:50), hoja por hoja; las arma el usuario. Avance 2026-11-22 21:50: creadas las que faltaban en `MOT & Packages`, Records, `Billing` y `Design Tickets`, todas apagadas, con los enlaces a las vistas de la 2.0; avisos de Pruebas fuera de la 2.0 apagados (AUTOMATIZACIONES AU-84, AU-85).
- K2-87: decidido (usuario, 2026-11-22): `Design Tickets` se queda, con su vista `DESIGN TICKETS` restringida por `DT Owner`, porque los tickets se reparten por responsable (VISTAS VK-50 a VK-53).
- K2-87b (2026-11-18 16:06): vista de clientes de la 2.0, sobre la maestra y restringida por `Client Access`, como `KMV - CUSTOMERS` de la 1.0; su enlace va en el aviso `Client | Status Update` (AUTOMATIZACIONES AU-14). Hecho (2026-11-22 21:50): `PROJECT KMV 2.0 - CUSTOMERS`, y `Client | Status Update` de la maestra ya enlaza a ella (VISTAS VK-00t5).
- K2-88: plan de paso a producción (ver mi opinión, K2-93).
- K2-89 (2026-11-18 15:19, SPEC-B20 HP-19; hecho, encendido en Railway desde el 2026-11-25): las listas de `Designers`, `Permitting Team`, `Records Owner` y `DT Owner` salen de `Contact List`. Preparado: `Contact List` con `Name`, `Email`, `Teams` y `Active` (columnas en inglés), 30 personas ordenadas por nombre, `Teams` sembrado con las listas actuales de la maestra (`Design` 18, `Permits` 12, `Records` 14, `Design Tickets` 7: es un punto de partida, `Records` y `Design Tickets` tienen a todos los que estaban en esas listas), una persona que faltaba agregada y todas con `Active` sin marcar. Columna fórmula `Check` en `Contact List` (2026-11-18 15:35, pedido del usuario: en el directorio sí, en la maestra no): `Missing email`, `No team`, `Inactive` o `Ready`; filtros por equipo o por `Check` los crea el usuario en la hoja (la API no crea filtros). Falta (usuario): corregir `Teams`, completar correos (17 de 30 tienen; para la persona de MOT, la cuenta con la que entra, K2-85e), el mismo nombre con y sin "Jr." son dos personas distintas, no un duplicado (usuario, 2026-11-24), marcar `Active` y después poner `APP_CONTACT_OPTIONS_ENABLED=true` y reiniciar. Quien quede sin correo o inactivo sale de la lista de su columna; las asignaciones ya hechas no cambian. `Teams` también tiene `Footage Alerts` (2026-11-19 18:59): quienes reciben el aviso de cambios de metraje de facturación (SPEC-B19 FH-05c); hoy, el ingeniero. Alternativas descartadas (2026-11-18, consulta del usuario): una lista u hoja por equipo (vuelve la duplicación), una casilla por equipo (4 columnas en lugar de 1, y una más por cada equipo nuevo), grupos de Smartsheet (sólo los maneja un administrador, no se ven en una hoja y exigen correo a cada miembro) y que la columna tome su lista de otra hoja (Smartsheet no lo permite con columnas de contacto; por eso lo hace el servicio).
  - Estado comprobado (2026-11-25, pregunta del usuario: si las listas de asignación son dinámicas y sólo muestran a quien deben; sólo lectura):
    - No lo son todavía: `APP_CONTACT_OPTIONS_ENABLED=false` en `backend/.env` y en Railway.
    - Las cuatro columnas de la maestra tienen listas fijas y aceptan cualquier contacto ("sólo valores de la lista" apagado): `Designers` 18, `Permitting Team` 12, `Records Owner` 14, `DT Owner` 7.
    - `Contact List`: 30 personas, 2 activas, las dos del equipo `Permits` (activadas para `Footage Alerts`).
    - Si se encendiera hoy: `Permitting Team` quedaría sólo con esas 2 personas y aceptaría sólo a ellas. Las otras tres columnas no cambiarían, porque un equipo sin nadie activo no se toca.
    - Para encenderlo:
      1. Completar `Contact List`: correo, equipos y `Active` de cada persona; la columna `Check` dice `Ready`.
      2. Revisar la lista que saldría para cada columna.
      3. Encender `APP_CONTACT_OPTIONS_ENABLED=true` en Railway y redesplegar.
    - Después es dinámico: el paso corre cuando cambia `Contact List` o la maestra (como mucho cada 30 s; igual cada 10 min) y deja en cada columna sólo a los activos de su equipo.
    - Hoy, en una lista actual hay una persona que no está en `Contact List`: al encender, sale de la lista si no se la agrega antes.
    - Completarla con el servicio encendido (pregunta del usuario, 2026-11-25): se puede.
      - El servicio sólo lee `Contact List`, nunca escribe en ella.
      - Con las listas apagadas, la maestra no cambia mientras se llena.
      - Lo único que hoy la usa es el aviso de metraje: recibe el correo quien esté activo con `Footage Alerts`.
      - Con las listas encendidas también se puede, pero cada columna queda al instante sólo con los activos de su equipo; por eso conviene completar todo antes de encender.
    - Encendido el 2026-11-25 16:00 (pedido del usuario: encender y completar `Contact List` con todo funcionando):
      - `APP_CONTACT_OPTIONS_ENABLED=true` en Railway y en `backend/.env`, con redespliegue: `SUCCESS`, sin avisos ni errores.
      - A las 16:01, `Permitting Team` quedó con las 2 personas activas y sólo acepta valores de su lista. `Designers` (18), `Records Owner` (14) y `DT Owner` (7) siguen como estaban, porque su equipo aún no tiene a nadie activo.
      - Las asignaciones ya hechas en las filas no cambian.
      - Desde ahora, cada persona que se complete en `Contact List` (correo, equipo y `Active`) aparece en su lista en uno o dos minutos. Al activar a la primera persona de un equipo, su lista queda sólo con los activos de ese equipo.
      - Corrección (2026-11-25): los correos que faltan no están en ninguna lista de la maestra (comprobado por nombre); no se pueden copiar de allí. Los tiene que conseguir el usuario.
      - En uso (2026-11-25, el usuario ya completó parte de `Contact List`): 12 personas activas. Las listas se rehicieron solas: `Designers` 9, `Permitting Team` 7, `Records Owner` 5 (antes 14) y `DT Owner` 5 (antes 7), todas iguales a lo que calcula el servicio y aceptando sólo valores de la lista.
      - Quedan 10 personas sin correo y una fila vacía en `Contact List`.
      - Quien estaba en la lista vieja de `Records Owner` o de `DT Owner` y ya no aparece necesita en `Contact List` su equipo y `Active`.
      - Revisión de `Contact List` (2026-11-25 16:50, sólo lectura): 12 activas, todas con correo y equipo (`Check` = `Ready`), sin correos repetidos. La fila 30 está vacía. Las cuatro listas de la maestra están al día.
      - Decisión del usuario: por ahora las pruebas sólo usan su propio contacto; los demás activos todavía no se prueban.
      - Lo único que hoy manda correos a otras personas es el aviso de metraje del servicio (encendido en Railway). Les llega a los activos de `Footage Alerts` (2 personas, ninguna es el usuario) y a los diseñadores del proyecto.
      - Las automatizaciones de aviso siguen apagadas; las dos `Auto | Default` sólo llenan celdas.
      - Para que en las pruebas sólo le llegue al usuario: `Footage Alerts` sólo en su fila, mientras dure la prueba.
- K2-96 (2026-11-22, pedido del usuario: evaluar en `Admin Center > API` si el consumo de API alcanza; sólo lectura): en 30 días hubo 32 344 llamadas, todas con el token de la cuenta dueña; las 30 más usadas son lecturas y suman 30 400. Las de la 2.0 suman unas 11 600; si la consulta de versión de la maestra corre cada 5 s (`IDS_MONITOR_POLL_SECONDS`), el servicio estuvo encendido unas 4 horas y usó unas 48 llamadas por minuto, el 16 % del límite de Smartsheet (300 por minuto por token; sólo adjuntos e historial de celdas cuentan 10). Para el prototipo alcanza de sobra. En producción no: hoy la maestra se lee unas 15 veces por minuto (cada paso de hoja de equipo, herencia, opciones y el ID Manager la leen por su cuenta) y cada lectura pide páginas de 500 filas; con las 6 329 filas de un año son 13 páginas por lectura, unas 190 llamadas por minuto sólo en la maestra y cerca de 280 en total a fin de año, con riesgo de 429 (el servicio reintenta, pero los IDs y las copias se atrasan). Antes de producción (junto con K2-94): leer la maestra una vez por pasada y compartirla entre los pasos, páginas más grandes o lectura de sólo las filas cambiadas (`rowsModifiedSince`), y saltar los pasos cuando la versión no cambió. Sin cambios de código todavía. Lo de código se hizo después en K2-96d (SPEC-B21).
- K2-96b (2026-11-22, aclaración del usuario: el backend queda encendido todo el día y se trabaja 8 horas): el monitor consulta la versión cada 5 s y, haya cambios o no, corre una pasada completa al menos cada 60 s (`ids/monitor.py`); con cambios o escrituras corre más seguido, y los pasos de hojas de equipo y `Obs` van como mucho cada 30 s. En cada pasada la maestra se lee completa unas 8 veces (ID Manager, herencia, opciones y los 5 pasos de hojas de equipo) y `Billing` 2 veces, más columnas, controles de hoja y conversaciones. Estimado a fin de año, con 13 páginas por lectura: unas 200 llamadas por minuto en las 16 horas sin trabajo (bajo el límite, pero sin necesidad) y más de 300 en las horas de trabajo con cambios seguidos (429, IDs y copias atrasados); a mitad de año ya se llega al límite en los picos. Smartsheet no publica un tope diario: el límite es por minuto, así que estar encendido 24 horas no lo rompe por sí solo; lo rompen las horas de trabajo. Con las tres correcciones de K2-96 quedaría en unas 15 por minuto sin trabajo y unas 100 en los picos.
- K2-96c (2026-11-22, pedido del usuario: ideas para leer menos con muchas filas; comprobado sólo con GET sobre `8. Crown Castle Fiber - Engineering Plan 2026`, 2 287 filas y 117 columnas): sin `page`/`pageSize` Smartsheet devolvió las 2 287 filas en un pedido (0,9 s, 8 columnas). `rowsModifiedSince` devolvió 16 filas de la última hora y 37 de las últimas 6, pero 2 166 de las últimas 24: una vez al día casi todas las filas figuran modificadas (2 137 el 2026-11-22, probablemente el recálculo de fórmulas con `TODAY()`), y no muestra filas borradas. Ideas, de más fácil a más trabajo: (1) leer sin paginar (13 pedidos por lectura pasan a 1); (2) guardar en memoria columnas y controles de workspace hasta que cambie la versión (hoy unos 30 pedidos por minuto); (3) saltar cada paso si ni la maestra ni su hoja cambiaron de versión desde la última vez (las horas sin trabajo quedan en las consultas de versión); (4) fuera de las 8 horas de trabajo, consultar la versión cada 1 a 5 minutos en vez de cada 5 s; (5) un freno propio en el cliente para no pasar de unas 250 llamadas por minuto, leyendo los encabezados `X-RateLimit`; (6) una sola lectura de la maestra por pasada, compartida por todos los pasos (hoy 8); (7) entre lecturas completas, leer sólo lo cambiado con `rowsModifiedSince`, con una lectura completa al empezar el día y cada pocas horas para ver borrados y el recálculo diario; (8) más adelante, en Railway o AWS, webhooks de Smartsheet en lugar de consultar (requiere una dirección pública sólo para ese aviso). Con (1) a (6), estimado a fin de año: unas 15 llamadas por minuto sin trabajo y 30 a 50 en los picos. Alcance (aclaración del usuario): todo se calcula para `PROJECT KMV 2.0`, la maestra única con los proyectos de todas las compañías (unas 6 329 filas por año de capacidad; 2026 proyecta unas 4 230); la hoja de Crown Castle sólo sirvió para medir porque la maestra 2.0 y la copia 1.0.0 de Pruebas tienen pocas filas (la 1.0.0, 17). La 2.0 tiene 5 columnas con `TODAY()` (`Project # Days`, `QC # Days`, `Process # Days`, `Sonde # Days`, `As-built # Days`), así que también tendrá el recálculo diario que marca casi todas las filas como modificadas. Son cambios internos del servicio: no tocan hojas, columnas, vistas, automatizaciones ni la forma de trabajar.
- K2-96d (2026-11-23, pedido del usuario: registro para saber qué pasa y mejorar el servicio, escalable y con las reglas de desarrollo): hecho y en Railway desde el 2026-11-24 17:53 (SPEC-B21). Registro de eventos con `GET /api/ids/logs` (errores de cada paso con su traza, consumo de API); ideas (1), (3), (4) y (5) de K2-96c: lectura en un pedido, pasos que se saltan si sus hojas no cambiaron (forzados cada 10 min; `Obs` cada 2), consulta lenta tras 2 min sin cambios y freno a 250 por minuto. Quedan para después (2), (6), (7) y (8).
- K2-97 (2026-11-22 23:25, pedido del usuario; hecho y en Railway desde el 2026-11-24 17:53, sin probar en vivo el correo): cuando facturación corrige el metraje en `Billing`, el aviso del servicio (FH-05c) llega al diseñador del proyecto (`Designers`), al ingeniero y a la persona de avisos de metraje que indicó el usuario (distinta de la coordinadora; su correo se tomó de los contactos de la cuenta y se completó en `Contact List`) (`Footage Alerts`, ambos activos) (SPEC-B19 FH-05d).
- K2-98 (2026-11-22, el usuario: probablemente se aloje en Railway o AWS; hecho: Railway desde el 2026-11-24, PEN-56): resuelve K2-91 (el servicio deja de depender de prender una máquina), pero no cambia el límite de API, que es por token (K2-96 sigue antes de producción). Hace falta: PostgreSQL en el mismo proveedor (hoy la dirección de la base está fija en `127.0.0.1` con un `pgpass` local en `services/ids/cli.py`: pasarla a una variable de entorno); el token como variable secreta del proveedor, nunca en el repositorio; sin URL pública (el servicio sólo llama a Smartsheet; las rutas del panel no se exponen sin login, PEN-08); una sola instancia, nunca dos réplicas ni la nube y el equipo Linux a la vez, porque cada base numera por su cuenta (B-16); mudar la base con respaldo y restauración, apagando antes el de Linux. Recomendación: Railway para este tamaño (servicio y PostgreSQL en un proyecto, variables secretas, despliegue desde GitHub); AWS si la empresa ya lo usa o lo exige (más piezas: App Runner, ECS o Lightsail, más RDS). Hecho el 2026-11-24 (PEN-56, SPEC-B22, `DESPLIEGUE_RAILWAY.md`): Railway, proyecto `KMV`, con el servicio `permisos_smartsheet` y su `Postgres`. La base va por variable de entorno (`IDS_DATABASE_URL`) y el token como variable del servicio; sin URL pública, una sola instancia, y el equipo Linux con su procesador apagado. Registro de IDs copiado y verificado; primer despliegue a las 17:53; prueba completa en vivo a las 18:28 (`KMV-26-0008`).
- K2-99 (2026-11-24 18:21, observación en la prueba del usuario; decidido y hecho el 2026-11-24): un `DT Owner` puesto en un permiso crea su propia fila en `Design Tickets`, porque el servicio la crea para cualquier fila con `DT Owner` (HP-14). K2-08 y K2-23 dicen una fila por proyecto, con `DT Owner` en el proyecto. Recomendado: limitar `Design Tickets` a proyectos. La fila ya creada no se borra (el servicio nunca borra); el usuario puede eliminarla a mano. Decidido y hecho (usuario, 2026-11-24): `Design Tickets` es para la fila del proyecto, como en las hojas originales, y ahí el equipo de permisos registra `Design Ticket` y `Mile Post`; el servicio ya no crea fila para un trámite (SPEC-B20 HP-14). La fila que creó la prueba de `KMV-26-0007` queda suelta: el servicio no la borra. Precisión (revisión del 2026-11-25): esa fila de `Design Tickets` no queda suelta. Su fila de la maestra (el permiso) sigue existiendo, así que el servicio la sigue actualizando, y lo que se escriba en ella vuelve a esa fila. Lo único que cambió es que ya no se crean filas nuevas para trámites. En Railway desde el despliegue del 2026-11-25 00:33.
- K2-100 (2026-11-24 18:26): proyectos de prueba en la maestra.
- K2-101 (2026-11-24, pregunta del usuario: qué pasa si se borran filas; revisado en el código, `childsheets/rules.py` `plan`):
  - Fila de la maestra (proyecto o trámite):
    - Sus filas en las hojas de equipo no se borran (el servicio nunca borra): quedan sueltas, sin datos al día ni resumen de vuelta, y el equipo las sigue viendo en su vista.
    - Su ID no se reutiliza nunca: si se vuelve a cargar, recibe uno nuevo y queda un salto.
    - Desaparece de `Parent Project`; `Linked Tracking` lo conserva.
    - Se pierden su `Obs` y sus conversaciones.
    - En Smartsheet, borrar un proyecto borra también los trámites que tiene debajo.
  - Fila de una hoja de equipo (`Permits`, MOT, Records, `Billing`, `Design Tickets`) cuya fila de la maestra sigue pidiéndola:
    - El servicio la vuelve a crear en el ciclo siguiente, sólo con el contexto y los datos iniciales de la maestra.
    - Defecto encontrado: en la pasada siguiente, sus columnas de resumen vacías vuelven a la maestra y borran lo que había. En `Permits`: el estado del trámite (`Project Status`), `Permit #`, `Permit Approved`, `Permit Expires` y `Permit Fee`. En MOT: el estado, `Custom MOT` y `TYPICAL MOT`. En `Design Tickets`: `Design Ticket` y `Mile Post`. En `Billing`: `Invoice Status` vuelve a `NOT INVOICED`.
    - Lo que sólo vivía en esa fila (datos de factura, del pedido de Records, conversaciones y adjuntos) se pierde.
    - La fila de paquetes (`Package`) no devuelve nada.
  - Recomendado: nunca borrar; cancelar (`CANCELLED` en la maestra se impone en la hoja del equipo, MP-92). Para quitar una prueba entera, borrar primero sus filas de la maestra y después las de las hojas de equipo, que ya no se recrean.
  - Arreglo propuesto, pendiente de decisión del usuario:
    - Al volver a crear una fila de equipo, llenar sus columnas de resumen con lo que tiene la maestra, para que no se borre nada allí.
    - Avisar en el registro de las filas de equipo sueltas, para revisarlas.
    - En `Billing`, `Invoice Status` es fórmula: lo único que protege los datos de factura es no borrar esas filas.
  - `Client Access` toma los contactos del cliente desde `Customer List` según `Customer`; hoy tienen contactos `BS-Blue Stream` (2), `CC-Crown Castle` (1) y `HC-Hotwire Communications` (1).
  - Una prueba con esos clientes queda visible para ellos en `PROJECT KMV 2.0 - CUSTOMERS` en cuanto la vista se les comparta, y sus avisos les escribirían si estuvieran encendidos.
  - Las pruebas van con `OT-Others`, que no tiene contactos.
  - Proyecto de prueba permanente: `KMV-26-0008` (filas 19 a 22, `DESPLIEGUE_RAILWAY.md` RW-08).
  - La prueba del usuario `KMV-26-0007` (filas 16 y 17) usa `HC-Hotwire Communications`: conviene pasarla a `OT-Others` o borrarla antes de compartir la vista de clientes.
- K2-102 (2026-11-24, decisión del usuario): mientras se prueba, todo queda como está: el servicio ya funciona. El arreglo de K2-101 espera; K2-99 se hizo después (2026-11-24 23:55). Al pasar a producción se borra toda la base (registro de IDs y comentarios ya copiados), en línea con empezar limpio (K2-93).
  - Borrar la base se hace junto con el cambio de maestra, nunca solo: con la misma maestra y sus IDs, el registro vacío no numera hasta inicializarse, y `Obs` volvería a copiar todos los comentarios viejos.
  - Orden:
    1. Respaldo de la base de Railway (`transfer.py` hacia una base local vacía).
    2. Procesador apagado en Railway (`IDS_MONITOR_ENABLED=false` y redespliegue).
    3. Base vacía: se borran las tablas o se recrea `Postgres`; al arrancar, las migraciones crean todo de nuevo (SPEC-B22 DP-04).
    4. Maestra de producción limpia y `IDS_MASTER_SHEET_ID` apuntando a ella.
    5. Registro inicializado (importar lo que ya tenga ID, o aprobar el número de inicio del año en `IDS_APPROVED_STARTS`).
    6. Procesador encendido.
  - Antes de producción también:
    - Arreglo de K2-101 (al recrear una fila de equipo no se borra nada en la maestra). K2-99 ya está hecho.
    - Token propio del servidor: hecho el 2026-11-25 (RW-32).
    - "Wait for CI" y comprobar GitHub Actions (RW-07).
    - Avisos encendidos con sus destinatarios.
    - Vista de clientes compartida sólo con proyectos reales (K2-100).
    - Quitar las filas de prueba en el orden de K2-101.
- K2-103 (2026-11-25, pregunta del usuario: cómo borrar filas a mano en Smartsheet sin tocar la base; revisado en el código, `ids/recovery.py` y `childsheets/rules.py`):
  - La base no se toca: el registro conserva el ID de la fila borrada y ese número no se vuelve a usar; el siguiente proyecto sigue contando y queda un salto. El procesador sólo trabaja con las filas que existen, así que el registro de una fila borrada no molesta.
  - La única excepción: una fila borrada entre la reserva de su ID y la confirmación queda `row_missing` para revisión, y su número tampoco se reutiliza.
  - Orden para borrar un proyecto o un trámite:
    1. En la maestra, la fila del proyecto: Smartsheet borra con ella los trámites que tiene debajo. Para un trámite solo, su fila.
    2. Después, sus filas en las hojas de equipo (`Billing`, `Design Tickets`, `Permits`, Records, `MOT & Packages`): ya no tienen fila en la maestra y el servicio no las vuelve a crear.
    3. Opcional: quitar el ID de las opciones de `Linked Tracking`, que conserva los IDs viejos; el servicio no lo vuelve a sumar porque el proyecto ya no existe. `Parent Project` se limpia solo.
  - Al revés (primero la hoja de equipo) no: el servicio recrea la fila vacía y borra en la maestra lo que esa fila había devuelto (defecto de K2-101).
  - No hace falta apagar el procesador. Si borra justo mientras el servicio escribe en esa fila, esa pasada puede registrar un error y la siguiente sigue normal.
  - Para un trámite que ya no va, lo indicado es cancelarlo, no borrarlo (MP-92).
- K2-104 (2026-11-25, pedido del usuario: ordenar `Producto` y borrar lo que no se usa, quedándose con la 2.0):
  - Dependencias comprobadas (sólo lectura):
    - La maestra 2.0 sólo referencia a `Customer List`, `Project Status List` y Records 2.0.
    - El servicio usa `Contact List`.
    - La vista `DESIGN` usa el reporte `KMV 2.0 | Design Projects`.
    - Ninguna vista ni fórmula de la 2.0 usa algo de la 1.0.
  - Hecho: `Contact List`, `Customer List` y `Project Status List` pasaron de `Producto/List Tools` a `Producto/PROJECT KMV 2.0 - Prototype/List`. Mismo ID: el servicio, `Client Access` y las demás fórmulas siguen igual.
  - Borrado el 2026-11-25, confirmado por el usuario ("borra todos los reportes que no necesitamos y cosas que no usamos; luego haremos los reportes que sí sean necesarios"). Antes de borrar, cada elemento se comprobó dentro de `Pruebas/Producto` y con su nombre:
    - la hoja `PROJECT KMV` (1.0 original);
    - la carpeta `PROJECT KMV` (`PROJECT KMV 1.0.0`, `Records Requests` y `Billing` de la 1.0);
    - la carpeta `Producto/Reports` (7 reportes de la 1.0);
    - `Project List` y `Designers List`, con su carpeta `List Tools`;
    - los 6 reportes de la 2.0 que no usa ninguna vista (K2-63): `Coordinator`, `Permits`, `MOT & Packages`, `Records`, `Billing` y `Design Tickets`.
  - Fuera de `Producto` no se toca nada: `Testing` y `Normalizacion de Datos - Piloto`.
  - Resultado:
    - 13 reportes, 6 hojas y 3 carpetas vacías (`PROJECT KMV`, `List Tools` y `Producto/Reports`).
    - `Producto` queda sólo con `PROJECT KMV 2.0 - Prototype`: las 6 hojas, `List` (3 catálogos) y `Reports` (`KMV 2.0 | Design Projects`, que sólo lee de la maestra 2.0).
    - Servicio en Railway sin errores después (359 llamadas con 200; sigue leyendo `Contact List` por su ID).
  - Sin borrar: `DV | New Records Request` de la maestra. El control de permisos de la sesión lo volvió a bloquear; la borra el usuario.
  - Sin borrar: la prueba del usuario `KMV-26-0007`, por si todavía la usa (K2-100).
- K2-105 (2026-11-25, pedido del usuario: revisar, sólo lectura, el `DASHBOARD HUB` de producción y su carpeta, y hacer algo así por año para el prototipo, dentro de `Pruebas`; propuesta, sin crear nada todavía):
  - Cómo está hecho hoy (workspace de producción, carpeta `Main Dashboard`):
    - `DASHBOARD HUB` es un menú: un título y 12 imágenes, cada una con enlace a un dashboard.
    - Hay una carpeta por tema y año (`Dashboard Projects 2023` a `2026`, `Production Dashboard 2025` y `2026`, `by Worker`, `Engineering & Permitting – All Customer`, `Enterprise`). Cada una tiene el dashboard, una hoja `Metrics` y a veces un reporte.
    - Las hojas `Metrics` cuentan con `COUNTIFS` entre hojas contra cada hoja de cliente del año (por condado, mes y tipo), con celdas fijas como `[Sep-Pr]10 + [Sep-Pr]41`: cada año hay que copiarlas y volver a apuntarlas a mano.
    - Los widgets son números (`CELLLINK`), gráficos sobre la hoja `Metrics`, un reporte de proyectos no terminados y textos.
  - Propuesta para la 2.0, en `Producto/PROJECT KMV 2.0 - Prototype/Dashboards/<año>`:
    - Un `HUB 2.0` y, por año: `Projects`, `Permitting`, `Production` y `Records & Billing`.
    - Una sola hoja `KMV 2.0 Metrics <año>`. En la 2.0 todo está en una maestra por año con todos los clientes, más las hojas de equipo, así que hacen falta pocas referencias y no una por cliente.
    - Los reportes de lista que se necesiten (proyectos sin terminar, permisos activos, facturas pendientes).
  - Cómo se armaría:
    - La hoja `Metrics`, sus referencias y fórmulas, con un script por API que se corre cada año contra la maestra de ese año (repetible).
    - Los reportes, con el conector.
    - Los gráficos, con el conector (`create_chart_from_prompt` y `add_charts_to_dashboard` sobre hojas, o `create_dashboard_with_ai`).
    - Las imágenes, el diseño y el menú, a mano o con Playwright autorizado.
  - Limitación: el prototipo tiene pocas filas de prueba, así que los dashboards se verán casi vacíos; sirven para probar las fórmulas.
  - Con Playwright (pregunta del usuario, 2026-11-25): la herramienta `herramientas/smartsheet_ui` ya está instalada en el equipo Linux con la sesión del usuario guardada. Con ella se puede manejar el navegador para lo que el conector no hace: imágenes, enlaces de cada imagen, diseño y edición de widgets. Es más lento y más frágil que la API, pero posible.
  - Atajo propuesto: copiar por API a `Pruebas` el `HUB` y un dashboard anual de producción (copiar sólo lee el original; producción no se toca). Las copias traen imágenes y diseño. Después, con Playwright, se apunta cada imagen y cada gráfico a lo nuevo de la 2.0.
  - Pendiente del usuario: qué dashboards y qué indicadores, y el visto bueno para crear.
- K2-106 (2026-11-25, pedido del usuario: copiar los dashboards de producción, leerlos con Playwright y armar los datos de la 2.0 por cliente, pensando en 2027; no activar avisos):
  - Hecho: 13 dashboards copiados a `Pruebas`, leídos con Playwright. 5 hojas de métricas 2026 por cliente, mes, condado, categoría y persona, armadas con un script repetible para 2027 (`DASHBOARDS_KMV_2.0.md` DB-01 a DB-21).
  - Sin avisos: las hojas de métricas no tienen automatizaciones y las copias no traen ninguna.
  - Hallazgo: la maestra 2.0 fue limpiada a mano el 2026-11-25 a las 16:52. Quedan `KMV-26-0001` (Crown Castle, 4 trámites) y `KMV-26-0002` (Blue Stream, 2 permisos) y una fila vacía. Se borró también la prueba permanente `KMV-26-0008` (K2-100).
  - Filas de equipo sueltas: `Permits` 4, MOT 4, Records 4, `Billing` 13 y `Design Tickets` 2. Cuentan en las métricas de Records y facturación (DB-31).
  - Siguiente: los dashboards de 2026 y el `HUB 2.0` (DB-30).
- K2-107 (2026-11-30, pregunta del usuario: cómo funcionan los MOT y los paquetes, y en qué momento se le asigna a la persona de MOT):
  - No hay columna de asignación: una sola persona hace MOT y paquetes de todos los proyectos (K2-85c). Por eso la vista `MOT & PACKAGES` no se restringe por usuario y sus avisos van a esa persona fija.
  - "Asignar" es pedir. En ese momento el servicio crea la fila en `MOT & Packages`, registra la fecha de pedido y avisa:
    - Paquete: la coordinación marca `Prepare Packages` en el proyecto, o en un permiso si el paquete es de ese permiso. Se crea la fila `Package` (AU-30, encendida) y el aviso `DV | New Package` (AU-32, apagado).
    - MOT: la coordinación crea en `PERMITS` el trámite `KMV-MOT` con su `Parent Project` y su `Agency`. El servicio lo pone bajo el proyecto y crea la fila `MOT` (AU-31, encendida) con el aviso `DV | New MOT` (AU-33, apagado).
  - Después, en la fila de MOT:
    - El diseñador de MOT llena `Design MOT QC` y pasa a `5. Design MOT Needs QC`; el aviso a la persona de MOT es AU-34.
    - La persona de MOT completa `Design MOT Completed`, `Custom MOT`, `TYPICAL MOT` y `5. Design MOT Completed`. El estado y las cantidades vuelven a la maestra.
  - En la fila de paquete: `Prepare Packages QC` y `Completed`; al llenar `Completed` el estado pasa solo a `3. Packages Completed` (AU-35, encendida).
  - Diferencia encontrada: AU-36 (`Alert | MOT Design Completed`) se planeó para avisar a la coordinación, que sigue con el permiso de MOT; la que está armada le avisa a la persona de MOT. Corregirla queda a decisión del usuario.
  - Si algún día lo hacen varias personas: una columna `MOT Owner` en `MOT & Packages` (no en la maestra), con la vista restringida y los avisos por esa columna.
  - Aclaración (pregunta del usuario): la coordinación decide si el proyecto necesita MOT o paquetes y lo pide en su vista. No le escribe a la persona de MOT: el aviso sale solo cuando el servicio crea la fila (AU-32, AU-33). Mientras esos avisos estén apagados, la persona de MOT ve los pedidos nuevos sólo al entrar a su vista.
  - Si el proyecto sabe solo qué necesita (pregunta del usuario): no. Ni el tipo (`KMV-P`, `KMV-Miscellaneous`) ni la categoría (`Task`) marcan que haga falta MOT o paquetes. Lo decide la coordinación: cada MOT es su propio trámite `KMV-MOT` (con su agencia) y cada paquete, la casilla `Prepare Packages`. Ofrecido: estudiar el historial de 2026 (sólo lectura) por si alguna agencia, cliente o categoría siempre los pide, para sugerirlos sin crearlos solos (ADR-B15).
- K2-108 (2026-11-30, dato del usuario: los diseñadores los asigna otra coordinadora, la de diseño, no la de proyectos; propuesta pendiente):
  - Hoy `Designers` se asigna en la vista `PROJECTS` de la coordinación de proyectos (VK-13).
  - La coordinación de diseño no tiene dónde hacerlo: la vista `DESIGN` está restringida por `Designers`, así que no ve los proyectos sin diseñador.
  - Propuesta: una vista nueva `PROJECT KMV 2.0 - DESIGN COORDINATION` sobre la maestra, filtrada a proyectos y sin restricción por usuario.
    - Editable: `Designers` y, si corresponde, `Drawing Due Date` y el avance de diseño.
    - El resto, de sólo lectura.
    - Se arma con Playwright (`dv_create.js`, `dv_apply.js`).
  - Propuesta: un aviso `DV | Project Needs Designer` en la maestra, apagado mientras se prueba. Cuando el servicio pone el ID a un proyecto sin `Designers`, avisa a la coordinación de diseño con el enlace a su vista.
    - Cuando ella asigna, `DV | New Project` (AU-12) ya avisa al diseñador.
  - Decidido por el usuario (2026-11-30): `PROJECTS` sigue pudiendo asignar `Designers`, por si acaso.
  - Hecho (2026-11-30):
    - Vista `PROJECT KMV 2.0 - DESIGN COORDINATION` (VISTAS VK-00j2), creada con Playwright y comprobada.
    - Aviso `DV | Project Needs Designer` (AUTOMATIZACIONES AU-17), creado apagado; lo enciende el usuario.
  - Falta compartir la vista con la coordinación de diseño.
- K2-109 (2026-12-01, pregunta del usuario: si Data Shuttle serviría para estos casos; se leyó la ayuda de Smartsheet, sin tocar nada):
  - Qué hace:
    - Sube un Excel o CSV a una hoja, por horario (la ayuda pone de ejemplo cada 15 minutos) o al llegar un adjunto. Puede reemplazar todo, o cruzar por una columna clave para agregar, actualizar y borrar las filas que dejan de cumplir un filtro.
    - Saca una hoja a Excel o CSV, a Drive, OneDrive o SharePoint, Box o un adjunto de Smartsheet.
    - La subida pide el plan avanzado (Advanced Work Management) y que un administrador la habilite; no se sabe si la cuenta lo tiene.
  - No sirve para la maestra y las hojas de equipo:
    - No arma madres e hijas.
    - No copia conversaciones, así que `Obs` dejaría de llenarse.
    - No numera.
    - No escribe en columnas con fórmula de columna.
    - Corre cada varios minutos.
    - De hoja a hoja hacen falta dos pasos.
  - Tampoco para las filas huérfanas: borra por filtro, no "lo que ya no está en la maestra". Además, el servicio nunca borra.
  - Tampoco para las métricas: las fórmulas entre hojas ya se actualizan solas.
  - Serviría para:
    - Cargar Excel que llegan de afuera (clientes, condados, contabilidad).
    - Respaldos programados de la maestra y las hojas de equipo a Excel, por ejemplo al cerrar un año.
  - Decisión del usuario: seguir así por ahora.
- K2-110 (2026-12-01, pedido del usuario: instrucciones y archivos nuevos para su proyecto de ChatGPT, porque los anteriores eran del modelo relacional `kmv_v4`): en `chatgpt/`.
  - `INSTRUCCIONES_PROYECTO.md`: el texto para pegar en la configuración del proyecto.
  - `00_LEEME_KMV_2.0.md`: el estado vigente (LC-xx), que manda sobre los demás archivos.
  - Se copian a `Share` con los docs de la 2.0, numerados del 00 al 10.
- K2-111 (2026-12-09, el usuario: el Admin Center muestra 381 556 llamadas de API en 30 días, todas con la cuenta del token, y nadie trabajó en el prototipo en 8 días; sólo lectura, el CSV de `Admin Center > API` y el registro de Railway):
  - Origen: 360 635 llamadas son del procesador sobre las hojas del prototipo, todas lecturas. No hubo escrituras desde el 2026-12-02. Las otras 20 921 son de hojas de prueba viejas, sin uso desde el 2026-11-14.
  - Por tipo: versión 192 383, hoja (filas) 118 564, columnas 52 954 y conversaciones 15 459.
  - Medido en reposo (registro de Railway, 23 minutos): unas 22 llamadas por minuto, unas 31 000 al día. SPEC-B21 estimaba unas 15.
    - La consulta de versión cada 30 s (CA-05) funciona.
    - Lo que sobra: el ciclo completo corre cada `IDS_MONITOR_INTERVAL_SECONDS` (60) aunque nada haya cambiado (`monitor.py`, `_wait`). El ID Manager no está detrás de `GatedStep` como los demás pasos y relee la maestra (versión, columnas y filas) en cada ciclo.
    - `Obs` relee la maestra, sus columnas y las conversaciones cada 2 minutos (CA-04).
  - No es un problema de cupo: es el 7 % de 300 por minuto, y Smartsheet no cobra por llamada. Sí lo es de desperdicio: casi todo ocurre sin nadie trabajando (noches y fines de semana). Con la maestra de producción (unas 6 000 filas) cada lectura pesa más, en tiempo y en CPU de Railway. Además, todo figura a nombre de la cuenta dueña del token.
  - Propuesta, pendiente de la decisión del usuario (completa K2-96c):
    - El ID Manager se salta, como los demás pasos, si la maestra y `Contact List` no cambiaron de versión y la pasada anterior no escribió ni falló. Corre igual cada 10 minutos.
    - `Obs` mira sólo las conversaciones cada 2 minutos y lee la maestra sólo si hay una nueva.
    - Fuera del horario de trabajo (por ejemplo de 20:00 a 7:00 de Lima y los domingos), consulta más lenta.
    - Estimado: de unas 22 a unas 3 llamadas por minuto en reposo, sin cambiar la respuesta en horas de trabajo.
    - Para producción, una cuenta de servicio aparte (SPEC-B22 DP-11), para que las llamadas no figuren a nombre de una persona.
  - Pregunta del usuario: si la API se cobra aparte. No: viene con el plan Business o Enterprise. El único límite es de 300 por minuto por token, y la página del Admin Center es de control, no de facturación (fuentes oficiales en la bitácora del 2026-12-09).
  - Hecho en código (2026-12-09, el usuario: "dale"; SPEC-B21 CA-06 a CA-08, 238 pruebas pasan):
    - El ID Manager se salta si la maestra no cambió.
    - `Obs` lee primero sólo las conversaciones y recuerda las de filas borradas.
    - Horario de descanso de 20:00 a 7:00 de Lima y los domingos, que se aplica sólo sin cambios recientes.
    - En horario de trabajo y con cambios, el procesador reacciona igual que antes.
    - Falta: push del usuario (Railway redespliega solo) y medir el consumo en el registro de Railway después del despliegue.
- K2-112 (2026-12-16, pedido del usuario: "borraremos todas excepto las 2"): quedan sólo dos Dynamic Views, `PROJECT KMV 2.0 - DESIGN` y `PROJECT KMV 2.0 - PERMITS TEAM`.
  - Borradas: `PROJECTS`, `PERMITS`, `DESIGN COORDINATION`, `MOT & PACKAGES`, `RECORDS`, `BILLING`, `DESIGN TICKETS` y `CUSTOMERS`.
  - Antes de borrarlas se documentó cada una al detalle y se guardó su configuración exacta, para poder rearmarlas (`vistas_anteriores/kmv_2_0_estado_2026-12-16.md` VA-80 a VA-92 y `respaldo_2026-12-16.json`).
  - Hojas, servicio y datos sin cambios: la maestra sigue con 79 columnas.
  - Pendiente del usuario (AUTOMATIZACIONES AU-88c):
    - 14 avisos encendidos enlazan vistas borradas. Decisión del usuario (2026-12-16): por ahora se dejan como están; más adelante se apagan, se les quita el enlace o se apuntan a otra cosa.
    - Por dónde trabajan ahora la coordinación y los equipos que perdieron su vista: la hoja directa, compartiéndola, o una vista nueva.

## Mi opinión (Claude)

- K2-90: el modelo funciona porque cada dato tiene un solo dueño y un solo lugar donde se escribe. Lo que más lo puede romper es lo mismo que rompía la 1.0: columnas nuevas "por si acaso" y gente escribiendo en celdas copiadas. Antes de agregar una columna, preguntar quién la llena y dónde la ven los demás; si la respuesta es "ya está en otra hoja", es una copia y va bloqueada.
- K2-91: el punto débil es el servicio: si está apagado, nada se numera ni pasa a las hojas de los equipos (las vistas siguen funcionando, pero se acumula `Pending ID`). En producción tiene que correr en un servidor que no dependa de que alguien prenda una máquina, y `Pending ID` por más de unos minutos es la alarma. Resuelto el 2026-11-24: el servicio corre en Railway (K2-98, PEN-56).
- K2-92: no movería diseño fuera de la maestra mientras la capacidad alcance (hoy 67 %): ganaría columnas a cambio de más piezas que sincronizar. Si un año la maestra pasa del 85 %, entonces sí: hoja `Design` con el mismo mecanismo.
- K2-93: para producción empezaría limpio: la 2.0 para los proyectos nuevos de un año (o desde una fecha de corte), y lo anterior se queda donde está, enlazado por `Linked Tracking` (que ya acepta IDs con cliente). Migrar 2026 a mitad de año mezcla dos formatos de ID y dos formas de trabajar en la misma hoja; no vale el riesgo.
- K2-94: antes de producción implementaría el cambio de tipo (K2-85) y una prueba con las vistas reales de dos o tres personas por una semana. Las vistas cortas (pocas columnas, paneles por campos con `Field Logic`) son la diferencia entre que la gente las use o vuelva a pedir la hoja completa.
- K2-95: `Design Tickets` me parece prescindible: dos campos que la coordinadora o el `DT Owner` podrían llenar en el proyecto desde su vista. La dejaría apagada salvo que el `DT Owner` sea alguien que no debe ver nada más. (Superado: el usuario decidió que se queda, K2-87.)

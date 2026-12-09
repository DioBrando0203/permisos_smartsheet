# KMV 2.0: contexto vigente para el proyecto de ChatGPT (LC-xx)

Estado al 2026-12-01. Este archivo resume lo que existe hoy y manda sobre los demás archivos del proyecto: si otro dice algo distinto, vale este y, después, el dato con fecha más reciente. Las personas se nombran por su rol, nunca por su nombre. Los IDs entre paréntesis (K2-xx, MP-xx, VK-xx, AU-xx, DB-xx, RW-xx) remiten al archivo donde está el detalle.

## Qué es

- LC-01: la organización usa Smartsheet para proyectos, diseñadores, permisos, clientes, contratos, pagos y facturación. La operación vigente es la 1.0: hojas de producción por cliente y por año, con mucha duplicación y carga a mano.
- LC-02: la KMV 2.0 es su reemplazo, todavía en prototipo y sólo en el workspace `Pruebas`. Todavía no está en producción. Una hoja maestra por año con todos los proyectos, hojas por equipo, listas de apoyo y una Dynamic View por rol (K2-01, MP-01 a MP-06).
- LC-03: un servicio propio, el procesador (Python, en Railway), hace lo que Smartsheet no puede. Numera proyectos, pone cada trámite bajo su proyecto, crea y mantiene las filas de las hojas de equipo, devuelve los resultados a la maestra, copia las conversaciones a `Obs`, avisa los cambios de metraje y llena las listas de asignación. Su PostgreSQL guarda sólo IDs y datos técnicos: Smartsheet es la única fuente de verdad (MP-60 a MP-79).
- LC-04: principio (ADR-B15, decisión del usuario): no reemplazar ninguna herramienta (Smartsheet, Jira, Salesforce) ni obligar a nadie a cambiar de hábito. Sólo se hace lo que Smartsheet no tiene, o lo que tiene pero claramente mejor.

## Dónde está (workspace `Pruebas`, `7965022790936452`)

- LC-10: carpeta `Producto/PROJECT KMV 2.0 - Prototype`; dentro, `List`, `Reports` (`5430691564414852`) y `Dashboards` (`3155568467699588`).
- LC-11: hoja maestra `PROJECT KMV 2.0 (Prototype)` (`1979884168761220`): 79 columnas, capacidad para unas 6 329 filas por año (2026 proyecta unas 4 230). Fila madre = proyecto (`KMV-P` diseño o `KMV-Miscellaneous` permisos). Fila hija = trámite (`KMV-Permit`, `KMV-Line`, `KMV-MOT`). Tras cualquier cambio de columnas, decir cuántas tiene.
- LC-12: hojas de equipo. Las llena el servicio y nadie crea filas en ellas a mano:
  - `Permits (Prototype)` (`3435959686483844`, 44 columnas).
  - `MOT & Packages (Prototype)` (`2866571577085828`, 34).
  - `Records Requests (Prototype)` (`3471473697312644`, 23).
  - `Billing (Prototype)` (`4630718656499588`, 43).
  - `Design Tickets (Prototype)` (`263146012102532`, 14).
- LC-13: listas de apoyo (carpeta `List`):
  - `Customer List` (`8537217871073156`): clientes; de aquí sale `Client Access`.
  - `Project Status List` (`6541648290074500`): estado, fase y si cierra el proyecto.
  - `Contact List` (`8285254227021700`): personas, equipos y si están activas; de aquí salen las listas de `Designers`, `Permitting Team`, `Records Owner` y `DT Owner`.
- LC-14: reporte en uso: `KMV 2.0 | Design Projects` (`3039907867217796`), base de la vista de diseño. Los demás reportes se borraron el 2026-11-25 (K2-104).
- LC-15: vistas (enlace `https://app.smartsheet.com/dynamicview/views/<id>`, VK-00w):
  - `PROJECT KMV 2.0 - PROJECTS` (`9141993d-83a6-4d81-bdb6-f1cb96d5fb49`): coordinación de proyectos, crea proyectos.
  - `PROJECT KMV 2.0 - PERMITS` (`ee083077-60d7-4c87-ad90-6efe3dd45327`): coordinación de proyectos, crea trámites.
  - `PROJECT KMV 2.0 - DESIGN COORDINATION` (`528b4eea-d54d-47a4-ad8f-330ffb27d0f9`): coordinación de diseño, asigna diseñadores.
  - `PROJECT KMV 2.0 - DESIGN` (`3c643074-3b7d-4d97-a03a-683b7d1ccdab`): diseñadores, cada uno lo suyo.
  - `PROJECT KMV 2.0 - PERMITS TEAM` (`1535739e-1eda-43c3-9ffa-4a2498306dd9`): equipo de permisos.
  - `PROJECT KMV 2.0 - MOT & PACKAGES` (`59309a5c-a33f-4b68-8464-bcdfe765fe26`): persona de MOT y paquetes.
  - `PROJECT KMV 2.0 - RECORDS` (`b53989d4-0e44-4aab-8bc3-a8e763aab856`): equipo de Records.
  - `PROJECT KMV 2.0 - BILLING` (`9b0a278a-354e-4094-912a-86a3bebb0c6b`): facturación.
  - `PROJECT KMV 2.0 - DESIGN TICKETS` (`4ddedf77-4834-45af-9aef-7a7e9d45a712`): responsables de Design Ticket.
  - `PROJECT KMV 2.0 - CUSTOMERS` (`ea399e51-7048-4841-9721-45ae3b804769`): cada cliente ve sus proyectos; sólo lectura.
- LC-16: métricas 2026 (carpeta `Dashboards/2026`, `200081212237700`): hojas `KMV 2.0 Metrics 2026 - Customers`, `Months`, `Counties`, `Categories` y `People`, con fórmulas entre hojas (DB-11). Copias de lectura de los dashboards de producción, con prefijo `REF |`, en `Dashboards/Reference - Production copies` (`4281468374542212`, DB-02).

## Quién hace qué

- LC-20: coordinación de proyectos: crea proyectos y trámites desde sus vistas y asigna el equipo de permisos, Records, paquetes, MOT y Design Ticket. Decide si un proyecto necesita MOT o paquetes (K2-107).
- LC-21: coordinación de diseño: asigna `Designers` desde su vista. `PROJECTS` también puede asignarlos, por si acaso (K2-108).
- LC-22: diseño: llena diseño, QC y metraje en la maestra desde su vista.
- LC-23: cada equipo (permisos, MOT y paquetes, Records, facturación, Design Tickets) trabaja sólo en su hoja, desde su vista. Lo que resuelve vuelve solo a la maestra.
- LC-24: facturación puede corregir el metraje en `Billing`. El servicio lo pasa a la maestra y avisa con el valor anterior y el nuevo (MP-70).
- LC-25: el cliente ve sus proyectos y `Obs` en `CUSTOMERS`, sólo lectura.
- LC-26: notas: siempre como conversación de la fila, nunca escritas en `Obs`. El servicio copia a `Obs` las de la maestra y las de `Permits`. Lo que empieza con `#internal` no se copia, porque `Obs` lo ve el cliente (MP-71, MP-71b).
- LC-27: un trámite que ya no va se cancela con `CANCELLED`; no se borra. Si se cargó con el tipo equivocado (por ejemplo `KMV-Permit` en vez de `KMV-MOT`), no se le cambia el tipo: se cancela y se crea otro con el tipo correcto (MP-92c, mientras K2-85 siga pendiente).

## Estado de cada pieza (2026-12-01)

- LC-30: procesador en Railway desde el 2026-11-24 (proyecto `KMV`, servicio más PostgreSQL). Tiene token propio de la misma cuenta. Sólo se redespliega con cambios de código. Costo medido: unos US$2 al mes, dentro de los US$5 del plan, con aviso de gasto a US$8. En la PC Linux quedó apagado: nunca dos procesadores, porque repetirían IDs (DESPLIEGUE_RAILWAY).
- LC-31: encendidas en el servicio: IDs, herencia, `Permits`, `MOT & Packages`, Records, `Billing`, metraje, `Design Tickets`, `Obs` (maestra y `Permits`) y listas de asignación desde `Contact List` (desde el 2026-11-25).
- LC-32: consumo de la API de Smartsheet: 300 llamadas por minuto por token, sin costo por llamada (incluida en el plan). El servicio se frena solo en 250. Sin trabajo usaba unas 22 por minuto. Desde el 2026-12-09 no relee la maestra si no cambió, y de noche y los domingos consulta más espaciado (K2-111, SPEC-B21 CA-06 a CA-08).
- LC-33: automatizaciones: las 28 de las seis hojas, encendidas desde el 2026-12-01 (AU-88b).
  - Cada aviso enlaza la vista de quien lo recibe. Los dos avisos de QC, que van al ingeniero y a la coordinación de diseño, enlazan `DESIGN COORDINATION` desde el 2026-12-01.
  - Casi todas las vistas sólo las tiene el dueño: quien recibe un aviso no la puede abrir hasta que se le comparta.
- LC-34: vistas: las 10 armadas. Con quién se comparte cada una lo decide el usuario; falta compartir `DESIGN COORDINATION` con la coordinación de diseño.
- LC-35: dashboards: las hojas de métricas 2026 están hechas y comprobadas. Los dashboards en sí y un `HUB 2.0` están pendientes (DB-30). Para 2027 se corre el mismo script con la maestra nueva (DB-20).
- LC-36: datos de prueba: en la maestra quedan los proyectos `KMV-26-0001` y `KMV-26-0002`. Hay filas de equipo huérfanas, de filas de prueba borradas en la maestra: `Permits` 4, `MOT & Packages` 4, Records 4, `Billing` 13 y `Design Tickets` 2. Inflan las métricas de Records y facturación (DB-31).

## Cobertura de las siete áreas

- LC-40: proyectos: maestra, `PROJECTS` y `PERMITS`.
- LC-41: diseñadores: `Designers` en la maestra, `DESIGN COORDINATION`, `DESIGN`, y la hoja `People` de métricas (carga y días por persona).
- LC-42: permisos: `Permits`, `MOT & Packages`, `Records Requests` y `PERMITS TEAM`.
- LC-43: clientes: `Customer List`, `CUSTOMERS` y el aviso de estado al cliente (apagado).
- LC-44: facturación: `Billing` y `BILLING`; `Invoice Status` vuelve a la maestra.
- LC-45: pagos: sólo el estado de cobro de cada factura en `Billing`. No hay registro de pagos.
- LC-46: contratos: no cubiertos en la 2.0. Cualquier propuesta sobre contratos o pagos es un pendiente nuevo y se marca así.

## Pendientes principales (detalle y orden en `KMV_2.0.md`)

- LC-50: probar el flujo completo con las vistas reales (K2-84) y encender los avisos con correo de a uno (AU-95).
- LC-51: mover la fila a la otra hoja de equipo cuando cambia el tipo de trámite (K2-85).
- LC-52: arreglar K2-101: si se recrea una fila de equipo, el servicio deja en blanco en la maestra lo que esa fila había devuelto.
- LC-53: antes de producción (K2-102): arreglo de K2-101, "Wait for CI", avisos con sus destinatarios, vista de clientes sólo con proyectos reales, filas de prueba fuera, y base vacía junto con la maestra nueva. La 2.0 entra limpia, para los proyectos nuevos desde una fecha de corte; lo anterior queda en la 1.0, enlazado por `Linked Tracking` (K2-93).
- LC-54: dashboards 2026 y `HUB 2.0` (DB-30).
- LC-55: decisiones abiertas: AU-36 avisa a la persona de MOT en vez de a la coordinación (K2-107); compartir vistas; limpiar las filas huérfanas.

## Ya evaluado y descartado (no volver a proponerlo sin un dato nuevo)

- LC-60: webhooks de Smartsheet, en lugar de consultar cada 5 a 30 s. No hacen falta con el consumo actual: el aviso no trae datos, se agrupan cada minuto y se apagan solos si fallan. Se revisa si las llamadas pasan de unas 150 por minuto (SPEC-B22 DP-13).
- LC-61: separar las consultas en otro servicio o worker: no ahorra llamadas, porque usa el mismo token y ya corre en segundo plano (DP-13).
- LC-62: Data Shuttle para sincronizar la maestra con las hojas de equipo:
  - No arma madres e hijas, no copia conversaciones, no numera y no escribe en columnas con fórmula de columna.
  - Corre cada varios minutos.
  - Su borrado es por filtro, no "lo que ya no está en la maestra".
  - Serviría para cargar Excel externos o para respaldos programados a Excel. Requiere un plan avanzado; no se sabe si la cuenta lo tiene (K2-109).
- LC-63: una lista u hoja por equipo para las asignaciones, una casilla por equipo, o grupos de Smartsheet: se eligió `Contact List` con `Teams` (K2-89).
- LC-64: sacar diseño de la maestra: sólo si un año pasa del 85 % de capacidad (K2-92).
- LC-65: migrar 2026 a la 2.0 a mitad de año: mezcla dos formatos de ID y dos formas de trabajar (K2-93).
- LC-66: reemplazar Jira o tener un CRM propio (ADR-B15).
- LC-67: el modelo relacional `kmv_v4` (archivos `.sql` de octubre): la 2.0 no guarda proyectos en una base propia, así que ya no aplica.

## Archivos de este proyecto

- LC-70: `00_LEEME_KMV_2.0.md`: este archivo.
- LC-71: `01_KMV_2.0.md`: estado completo, decisiones y pendientes (K2-xx).
- LC-72: `02_MAPA_README.md`, `03_MAPA_HOJAS_Y_PIEZAS.md`, `04_MAPA_SERVICIO_Y_FLUJO.md` y `05_MAPA_DIAGRAMAS.md`: el mapa (MP-xx). Hojas, vistas, reportes y automatizaciones; qué hace el servicio y el flujo de un proyecto; diagramas en Mermaid.
- LC-73: `06_VISTAS_KMV_2.0.md`: cómo está armada cada vista (VK-xx).
- LC-74: `07_AUTOMATIZACIONES_2.0_RESUMEN.md` y `08_AUTOMATIZACIONES_KMV_2.0.md`: lista y guía de las automatizaciones (AR-xx, AU-xx).
- LC-75: `09_DASHBOARDS_KMV_2.0.md`: dashboards de producción leídos y métricas de la 2.0 (DB-xx).
- LC-76: `10_DESPLIEGUE_RAILWAY.md`: cómo corre el procesador en Railway, costos y operación (RW-xx).
- LC-77: los archivos copian los del repositorio (`backend/docs`). Las rutas que mencionan, como `../KMV_2.0.md`, son del repositorio: aquí, `01_KMV_2.0.md`.

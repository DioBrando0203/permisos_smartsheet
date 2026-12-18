# Bitácora (backend)

Una entrada por tarea, la más reciente al final. Formato fijo:

```text
## AAAA-MM-DD HH:MM -05:00 Título corto
Estado: terminada | parcial | bloqueada
Cambios: qué se tocó
Evidencia: comandos ejecutados y resultado real
Notas: decisiones, ADR o bloqueos relacionados
```

No se registran nombres ni correos de personas reales.

## 2026-10-12 11:30 -05:00 Documentación inicial y configuración del token

Estado: terminada
Cambios: `backend/.env` con `SMARTSHEET_ACCESS_TOKEN`, `.env.example`, `.gitignore`; README, AGENTS; docs de backend (guía, arquitectura, requerimientos, SPEC-B01 a B04, ADR-B01 a B09, reglas PY/SM/ES/QB, patrones, API, stack, calidad, bloqueos) y de frontend (guía, arquitectura planificada, specs en borrador, reglas P/E/UX/C, patrones UI/UX, sistema visual).
Evidencia: lecturas reales con curl contra la API 2.0 (ver `calidad/RESULTADOS.md`); ninguna escritura.
Notas: estructura y metodología tomadas de `extractor_metadata` (SDD, docs para IA con IDs citables). Escrituras de `/shares` pendientes de verificar (B-01, PEN-07).

## 2026-10-12 12:40 -05:00 Backend: CRUD de permisos, directorio con contactos y modo solo lectura

Estado: terminada (escrituras reales pendientes de PEN-07 por decisión del usuario)
Cambios: `pyproject.toml`, `requirements.lock`, `app/` completo (config, errores, Origin, cliente Smartsheet con reintentos y paginación, reglas de permisos, caché, servicios de hojas, permisos y directorio, rutas), `tests/` con respx. Puertos 8710 y 5710 (pedido del usuario). `APP_READ_ONLY=true` en `.env`. Docs: ADR-B10 (directorio), ADR-B11 (solo lectura), specs B01 a B04 implementadas, API, arquitectura, requerimientos.
Evidencia: ver `calidad/RESULTADOS.md` (53 pruebas, ruff, lecturas reales, escrituras bloqueadas).
Notas: `/contacts` no es la lista de gente con acceso: es la libreta del dueño del token (ADR-B10). El usuario no quiere crear ni cambiar nada por ahora; probará crear un usuario después (PEN-13).

## 2026-10-12 13:10 -05:00 Hoja por código de permalink y ejemplo en Swagger

Estado: terminada
Cambios: `{sheet_id}` acepta el id numérico o el código del permalink (`SheetService.resolve_id`, dependencia `SheetId` en `api/deps.py`); ejemplos de Swagger con una hoja real (SPEC-B01 7 y 8, CA-07; API.md).
Evidencia: 54 pruebas aprobadas; ruff limpio. Contra la cuenta real, el permalink `QMFVM7v3…` y el id `1842596423880580` devuelven la misma hoja con 30 permisos (28 editables).
Notas: el usuario intentó usar el código del permalink como id; ahora funciona.

## 2026-10-12 14:10 -05:00 Auditoría, comparación, resumen de acceso y operaciones masivas

Estado: terminada (ejecución real de operaciones masivas pendiente de PEN-07)
Cambios: SPEC-B05 y SPEC-B06; ADR-B12 y ADR-B13; `services/audit_rules.py`, `reports.py`, `bulk_plans.py`, `bulk.py`; `models/reports.py`, `bulk.py`; rutas `reports.py` y `bulk.py`; `PeopleService` expone contactos, organización y permisos por hoja con caché; `ShareService.ensure_writable` público. Ejemplos de Swagger: planes Crown Castle 2026 y 2025 (pedido del usuario).
Evidencia: `calidad/RESULTADOS.md` (71 pruebas, lecturas y simulaciones reales).
Notas: los planes antiguos se siguen modificando, por eso el resumen no infiere inactividad sólo por fecha.

## 2026-10-12 14:45 -05:00 Marca de Dynamic View y revisión de riesgos de la cuenta

Estado: terminada
Cambios: `APP_DYNAMIC_VIEW_SHEETS` y `has_dynamic_view` (PEN-17, B-07); SPEC-B07 con `GET /api/review` (`services/account_review.py`); `audit_rules.build_facts` compartido con la auditoría por hoja; PEN-18 a PEN-20 nuevos; trazabilidad y OAuth anotados en PEN-08.
Evidencia: `calidad/RESULTADOS.md` (75 pruebas; revisión real de 100 hojas).
Notas: el usuario preguntó por replicar Dynamic View en el servicio; se desaconsejó (trazabilidad a nombre del token, seguridad, términos de Smartsheet, límite de 300 por minuto) y se propusieron mejoras de gobierno de permisos.

## 2026-10-16 -05:00 Arranque sin escribir el puerto

Estado: terminada
Cambios: `iniciar.py`, `backend/app/launcher.py`, `APP_PORT` en `Settings` (orígenes del puerto real), `tests/test_launcher.py`; README (sección Arranque), AGENTS, RQ-15, ADR-B14, arquitectura.
Evidencia: `calidad/RESULTADOS.md`.
Notas: pedido del usuario: un solo puerto y, si no está libre, uno al azar.

## 2026-10-16 -05:00 Arranque con `python run.py`

Estado: terminada
Cambios: `backend/run.py` (mismo lanzador); README y AGENTS.
Evidencia: con el entorno activado, `python run.py` arrancó en 8710 y `/api/health` respondió; instancia de prueba detenida.
Notas: el usuario quiere `cd`, activar el entorno y un solo comando sin argumentos.

## 2026-10-16 -05:00 Un solo modo de arranque

Estado: terminada
Cambios: se quitó `iniciar.py` de la raíz por pedido del usuario; el arranque es sólo desde `backend` con `python run.py`. README, AGENTS, ADR-B14, RQ-15, arquitectura y docstrings actualizados. Las entradas anteriores de bitácora y resultados que mencionan `iniciar.py` se conservan como historial.

## 2026-10-16 -05:00 Guía de levantamiento y fuentes de actividad

Estado: terminada
Cambios: `LEVANTAMIENTO.md` (Windows y Linux) enlazado desde README; B-08 y PEN-21; resultados de las pruebas de actividad.
Evidencia: `calidad/RESULTADOS.md`.
Notas: el usuario preguntó por logs de quién modifica qué; no existe endpoint propio (PEN-09 pendiente) y Event Reporting no está en el plan.

## 2026-10-16 -05:00 Actividad de una hoja, directo de Smartsheet

Estado: terminada (backend)
Cambios: SPEC-B08; `client.list_columns`, `list_rows_with_authors`, `get_row_filled_columns`, `get_cell_history`; `services/activity_rules.py`, `activity.py`; `models/activity.py`; `routes/activity.py`; aviso de cuenta dominante.
Evidencia: `calidad/RESULTADOS.md`.
Notas: el usuario creía que el registro de actividad de la web tenía API; se verificó que no (404) y que Event Reporting no está en el plan (403).

## 2026-10-16 -05:00 Event Reporting y plan Enterprise

Estado: terminada
Cambios: B-08 precisado (complemento de pago aun en Enterprise); PEN-22.
Evidencia: `/events` 403 1013 con tres variantes de parámetros; documentación y comunidad de Smartsheet.
Notas: el usuario preguntó si siendo Enterprise sí tendría el registro.

## 2026-10-16 -05:00 Webhooks, includeAll retirado y propuesta de servicios propios

Estado: terminada (investigación)
Cambios: B-09, PEN-23, PEN-24; resultados de webhooks.
Evidencia: `calidad/RESULTADOS.md`.
Notas: el usuario preguntó si podemos cubrir lo que Smartsheet hace mal sin Jira ni Salesforce.

## 2026-10-16 -05:00 Organización, última conexión, calidad de datos y exportación

Estado: terminada
Cambios: PEN-14 (`/users/sheets`, `in_my_list`, `owner_email`, `scope`, `NOT_SHARED_WITH_TOKEN`); PEN-15 (`last_login`); SPEC-B09 (`columns`, `quality`, `quality_rules`); PEN-12 (`export/access.csv`); lectura de filas generalizada (`client.list_rows`) y columnas con caché en `SheetService`; BOM con nombre explícito.
Evidencia: `calidad/RESULTADOS.md`.
Notas: el usuario pidió continuar con endpoints y servicios que mejoren lo que falta (ADR-B15).

## 2026-10-16 -05:00 Salud de las automatizaciones (PEN-25)

Estado: terminada
Cambios: SPEC-B10; `client.list_automation_rules`, `RawAutomation`, `mappers.to_automation`; `services/automation_rules.py`, `automations.py`; `models/automations.py`; `routes/automations.py`; `client.py` dividido en `client.py` y `transport.py` (PY-01).
Evidencia: `calidad/RESULTADOS.md`.
Notas: se corrigió la hipótesis previa (no fallan por `Designer1`: ninguna regla la usa). Se le dijo al usuario.

## 2026-10-16 -05:00 Referencias entre hojas y logs de httpx

Estado: terminada
Cambios: SPEC-B11 (`services/references.py`, `routes/references.py`, `quality_rules.normalized_values` y `missing_references`; `QualityService.rows`, `find_column` y `limit_issues` públicos); B-10 (httpx en WARNING).
Evidencia: `calidad/RESULTADOS.md`.
Notas: el usuario aprobó seguir con la validación entre hojas; no hay hoja maestra de Record IDs, se usó el catálogo de diseñadores. Nombres reales sólo se mostraron al usuario en la conversación, no en docs.

## 2026-10-16 -05:00 Carga y acceso de diseñadores (SPEC-B12)

Estado: terminada
Cambios: SPEC-B12; `services/workload_rules.py`, `designers.py`; `models/designers.py`; `routes/designers.py`; configuración `APP_DESIGNER_*`, `APP_STATUS_COLUMN`, `APP_CLOSED_STATUSES` (en `.env` y `.env.example`); `ReferenceService.catalog` público; PEN-27.
Evidencia: `calidad/RESULTADOS.md`.
Notas: el usuario pidió un servicio que Smartsheet no tenga y que combine los endpoints existentes (ADR-B15).

## 2026-10-16 -05:00 F0 del backend: build del panel, `.port`, Smartsheet falso y Swagger

Estado: terminada
Cambios: `app/frontend.py` y `create_app(frontend_dist=...)` (F0-B1); `.port` en `launcher` con cierre ordenado y SIGTERM, `.gitignore` (F0-B2, B-11); `tests/fake_data.py`, `tests/fake_smartsheet.py`, `test_fake_smartsheet.py` (F0-B3); `routes/review.py` con un solo grupo y prueba de grupos únicos (F0-B4).
Evidencia: `calidad/RESULTADOS.md`.
Notas: el usuario pidió "arreglarlo" y qué es el Smartsheet falso; se explicó y se implementó.

## 2026-10-29 17:01 -05:00 Servidores de prueba con escrituras habilitadas

Estado: en curso
Cambios: por instrucción explícita del usuario, `backend/.env` usa `APP_READ_ONLY=false`; se inició backend en 8710 y frontend Vite en 5710.
Evidencia: `GET /api/health` directo y mediante el proxy del frontend devolvieron 200 con `read_only:false` a las 17:01 -05:00.
Notas: no se ejecutó ninguna escritura. La prueba manual de POST, PATCH o DELETE sigue requiriendo una hoja y un correo de prueba designados por el usuario (PEN-07).

## 2026-10-30 17:16 -05:00 Especificación del mapa (PEN-29)

Estado: terminada (sólo documentación; PEN-29 sigue sin código)
Cambios: nuevos RQ-26, PEN-29 con fases M1 a M6, SPEC-B14 (borrador), ADR-B16 (módulo del mismo backend, en Python) y ADR-B17 (fuentes GIS públicas y datos de propietarios), ambos en propuesta; índice de `README.md` actualizado.
Evidencia: consultas GET reales sin sesión a FDOT y FDACS el 2026-10-30, que reproducen el caso de control de OSP (vía 87281000, sección 281, milepost 3.124 a 3.839), detalladas en `future_docs/GIS_PUBLICO_FLORIDA.md` y `future_docs/MAPAS_JURISDICCION_PARCELAS.md`. No se ejecutaron pruebas automáticas: no hubo cambios de código.
Notas: ADR-B16 y ADR-B17 requieren aprobación del usuario antes de M1. Sin dependencias nuevas previstas en el backend.
## 2026-10-30 17:41 -05:00 Mapa GIS base (PEN-29, M1-M2)

Estado: en curso
Cambios: aprobadas ADR-B16 y ADR-B17; implementados transporte GIS sin token, reglas puras, caché de una hora, `GET /api/map/point`, `/segment` y `/sources`, contrato y pruebas simuladas.
Evidencia: 137 pruebas, ruff limpio y GET manual del tramo de control: SR 953, `87281000`, sección `281`, mileposts 3.124 a 3.839; las ocho fuentes respondieron `ok`.
Notas: no hubo escrituras en Smartsheet. Quedan M5/M6 y el E2E del mapa.

## 2026-10-30 19:27 -05:00 Entorno en Windows y GIS falso para E2E (PEN-29)

Estado: terminada
Cambios: entorno aislado en un equipo Windows nuevo (`backend/.venv` con Python 3.14.7; nada global). Nuevos `tests/fake_gis.py` y `tests/fake_gis_data.py` (GIS falso con la vía sintética del caso de control), `tests/e2e_backend.py` (backend para el E2E del frontend, solo lectura, sin leer token ni URL de `.env`) y sus pruebas. Docs del buscador agregado en el commit "mapa mejorado": SPEC-B14 (punto 9, contrato `MapSearch`, CA-12 y CA-13, fuente del Censo), `estilos/API.md`, `ARQUITECTURA.md`, PEN-29 y `PLAN_CALIDAD.md`. Nuevo B-12 (Python 3.11 a 3.13) con el requisito corregido en `LEVANTAMIENTO.md`, `README.md` y `STACK.md`.
Evidencia: `pytest` 156 aprobadas; `ruff check` y `ruff format --check` sin observaciones (detalle en RESULTADOS).
Notas: el geocodificador del Censo es una fuente nueva que ADR-B17 no nombraba; queda pendiente confirmarla con el usuario y verificar el buscador con GET reales. B-12 queda abierto hasta decidir entre corregir las anotaciones o exigir 3.14. No hubo escrituras en Smartsheet.

## 2026-10-30 20:28 -05:00 PEN-30: fuente caída y parcela de respaldo

Estado: terminada para Broward
Cambios: `transport.py` con plazo de conexión de 5 s, sin reintentos si no conecta y pausa de 120 s para ese host; respaldo de parcelas de Broward en `MapService` (`broward_parcels`, sólo folio) y `Parcel.source`; ajustes nuevos en `config.py`; fuente en `/api/map/sources`; GIS falso y backend del E2E apuntados también al respaldo. Docs: PEN-30 y PEN-31 en REQUERIMIENTOS, SPEC-B14 (CA-14 y CA-15), `API.md`, ampliación de ADR-B17, B-13 (FDACS sin conexión) y B-14 (recarga de Uvicorn en Windows), `PLAN_CALIDAD.md`.
Evidencia: 160 pruebas y ruff limpio; manual: de 60,8 s a 6,0 s y 1,6 s con folio (detalle en RESULTADOS).
Notas: otros condados siguen sin respaldo; condiciones de uso de la capa de Broward por revisar (MJ-PEN-06). Los puntos consultados mientras FDACS falla quedan en caché una hora sin uso ni propietario. Sólo `refresh=true` los vuelve a pedir: el panel no lo ofrece todavía ("Reintentar" sólo aparece ante un error y no salta la caché del backend); anotado en PEN-30.

## 2026-10-30 21:11 -05:00 PEN-32 trazo y PEN-33 contornos de parcelas

Estado: terminada
Cambios: commit 9cc3e8f subido a main a pedido del usuario. Nuevos trace_rules.py (puro), map_trace.py, map_parcels.py y gis/timing.py (medición compartida con el buscador); GisClient.query_box; GET /api/map/trace y /api/map/parcels; modelos WorkLocation, MapTrace y ParcelOutlines; osp_row.state_road_id del tramo pasa a ser la ruta (SR 953), como OSP; Turnpike con la capa 13 (D8). GIS falso con rectángulos, distritos y parcelas de Miami-Dade. Docs: PEN-32 y PEN-33, SPEC-B14 (puntos 10 y 11, CA-16 a CA-19), API.md, ARQUITECTURA.md, ampliación de ADR-B17, PLAN_CALIDAD.md y GIS-PEN-01 en future_docs.
Evidencia: 176 pruebas y ruff limpio; GET reales del trazo y de los contornos (detalle en RESULTADOS).
Notas: falta comparar el Turnpike con OSP en un tramo del Turnpike; Palm Beach y Martin sin contornos propios (usan FDACS, inaccesible desde este equipo, B-13).

## 2026-10-31 10:18 -05:00 Ubicarse por condado, ciudad, calle y cruce (PEN-34)

Estado: terminada
Cambios: `GET /api/map/counties`, `GET /api/map/area` y `county`/`city` en `/api/map/search`; cruces "A & B" desde el FDOT (capa 6 de RCI, con milepost del cruce), el geocodificador del Censo y un cálculo con calles TIGER; calles locales del Censo dentro de la zona; filtros por inicio de palabra (`word_like`). Nuevos `map_places.py`, `map_streets.py` y `map_geometry.py` (puro); `GisClient.query_where` con rectángulo y simplificación; `gis_tiger_roads_url`. El transporte trata una respuesta que no es JSON como fuente caída y salta ese host (B-15). GIS falso con condado, ciudades, cruces y TIGER; E2E apuntado al TIGER falso.
Evidencia: 188 pruebas, `ruff check` y `ruff format --check` limpios a las 10:16. GET reales el 2026-10-31: 67 condados; Broward con 31 municipios; Fort Lauderdale con su contorno; Las Olas y 3rd Ave en MP 0.258 de `86000142`; Broward Blvd y Andrews Ave en MP 6.773 de `86006000`; Las Olas Blvd y Broward Blvd "no se cruzan, a 292 m". Después el Censo bloqueó la IP (HTML "Request Rejected"); con la corrección la búsqueda responde 200 con el cruce del FDOT y el Censo marcado como caído.
Notas: B-15 abierto del lado del Censo (se levanta solo). SPEC-B14 puntos 9, 12 y 13, CA-20 a CA-22; API.md y ARQUITECTURA actualizados. Sin commit.

## 2026-10-31 10:58 -05:00 Trazo ajustado a la LRS del FDOT (PEN-35)

Estado: terminada
Cambios: `MapTrace.input_length_mi`; longitudes de filas y total desde las LineString LRS oficiales; prueba de la regla geométrica y del contrato de trazo. SPEC-B14, API y el backlog actualizados.
Evidencia: 189 pruebas de backend, Ruff y formato limpios; ver `calidad/RESULTADOS.md`.
Notas: no se implementó enrutamiento ni se cambió ninguna escritura o configuración de Smartsheet.
Entrega: commit local `d091361` creado. El `git push` del 2026-10-31 10:59 -05:00 no llegó a GitHub porque el entorno no dispone de credenciales; queda pendiente de una sesión autenticada.

## 2026-10-31 11:30 -05:00 Integridad del trazo (PEN-37)

Estado: terminada
Cambios: `lrs_slicing.py` une fragmentos contiguos por M/posición; `map_rules` corrige escala de longitud por latitud; `trace_rules` separa salidas/regresos y estima cobertura. Contrato con porcentaje, distancia sin vía y longitudes desconocidas en `null`. B-16, specs, API, arquitectura y plan de calidad sincronizados (PY-01, PY-14, PY-21).
Evidencia: 205 pruebas, Ruff y formato; GET reales de control, inverso y salida/regreso, detallados en RESULTADOS. El trazo parcial real tiene 57.2 % asociado y 0.380 mi sin vía dentro del radio.
Límite: no se verificó el algoritmo de OSP con los mismos vértices; la evidencia anterior del control era reconstrucción desde medidas, precisada en SPEC-B14 y GIS_PUBLICO_FLORIDA. No se tocó configuración ni datos de Smartsheet.
Entrega: commit local `a02cd17`; `git push` falló por falta de credenciales HTTPS en esta sesión (`could not read Username`). Pendiente subir desde una sesión autenticada.

## 2026-10-31 12:40 -05:00 Cierre del ajuste automático (PEN-38) y cruces recortados (PEN-39)

Estado: terminada
Cambios: PEN-38 llegó implementada y en curso en el commit `d2c9999` (grafo LRS local, búsqueda del recorrido, respaldo estricto y avisos); se verificó con datos reales y se cerró. PEN-39: `map_query.crossing_filters` reintenta sin el tipo de vía final y `StreetFinder._fdot_crossings` lo aplica a la calle que cruza y a la vía, sin repetir vías probadas. SPEC-B14 (capa 6 y punto 9, CA-29), REQUERIMIENTOS, plan de calidad y RESULTADOS actualizados.
Evidencia: 220 pruebas, Ruff y formato limpios. Lecturas reales del GIS del FDOT detalladas en `calidad/RESULTADOS.md`: control exacto, desplazamientos lateral de 45–50 m corregidos, diagonal reconstruida en dos filas y "Federal Hwy & Sunrise" encontrado.
Límite: sigue sin compararse con OSP usando los mismos vértices (OSP-PEN-01); las conexiones entre vías son geométricas, no confirman giros ni pasos a desnivel. Sin lecturas ni escrituras de Smartsheet.
## 2026-11-03 10:11 -05:00 Plan de servicios futuros (PEN-24)

Estado: documentado, sin implementar.
Cambio: ampliado PEN-24 con el plan de IDs, catálogos, selectores, validación y supervisión, y una base mínima de estado operativo para el servicio futuro. Detalle y fases en `future_docs/SERVICIOS_SMARTSHEET_BD.md`.
Evidencia: revisión de documentación y del texto proporcionado por el usuario; sin pruebas ni acceso a Smartsheet. El panel sigue sin base de datos y en modo solo lectura.

## 2026-11-03 10:13 -05:00 Esquema PostgreSQL para IDs (PEN-24)

Estado: esquema preparado; instalación en Windows y servicio pendientes.
Cambios: ADR-B18, dos tablas y guía de instalación en `servicios/ids/`; panel y modo solo lectura sin cambios.
Evidencia: PostgreSQL 18 temporal ejecutó el esquema y aceptó una reserva sintética; rechazó número duplicado y ámbito inexistente. Sin acceso a Smartsheet.

## 2026-11-03 10:20 -05:00 Base PostgreSQL creada en Linux (PEN-24)

Estado: base y esquema creados; servicio y usuario de aplicación pendientes.
Evidencia: el usuario ejecutó el esquema y compartió `COMMIT` y la salida de `\dt` de `galp_servicios` con `secuencia_id` y `asignacion_id`, ambas propiedad de `postgres`. No se verificó conexión propia ni se accedió a Smartsheet.

## 2026-11-03 10:23 -05:00 Validación de asociaciones (PEN-24)

Estado: implementada en solo lectura; configuración del piloto pendiente.
Cambios: SPEC-B15, endpoint y reglas de asociaciones con catálogo configurable, y regla de escritura exclusiva para workspace `Pruebas` (PY-21, SM-02, ADR-B11). Catálogos, IDs y selectores no implementados.
Evidencia: 222 pruebas aprobadas, Ruff y formato correctos. Consultas GET reales identificaron las cuatro hojas y sus columnas; comparación tentativa de Tareas contra Proyectos con 2 referencias desconocidas, sin confirmar aún que las columnas elegidas representen la relación correcta. Ninguna escritura.

## 2026-11-03 10:39 -05:00 Motor de reservas de IDs (PEN-24)

Estado: motor independiente y plan puro de catálogo implementados; integración real incompleta.
Cambios: reglas de formato, inicialización atómica, transacciones, auditoría e idempotencia; migración 002 preparada sin aplicar; relación principal y workspace confirmados por el usuario. SPEC-ID01 y SPEC-B15 actualizadas.
Evidencia: 226 pruebas, Ruff y formato aprobados; pruebas concurrentes en PostgreSQL temporal. Lecturas GET del piloto: 19 IDs visibles canónicos, 6 relaciones principales revisadas sin problemas. No se conocen máximos de filas eliminadas; sin inicializar base real ni escribir en Smartsheet.

## 2026-11-03 10:45 -05:00 Preparación de integración de IDs (PEN-24)

Estado: parcial; migración e importación reales, conector y ejecución DRY_RUN pendientes.
Cambios: validación de inventario, carga opcional de máximos históricos conocidos, reglas puras de simulación y recuperación, script de respaldo y migración 002. Escritura remota bloqueada hasta resolver concurrencia y verificación de workspace.
Evidencia: 229 pruebas aprobadas, Ruff, formato y sintaxis shell correctos. GET reales: 19 IDs validados en memoria, 38 consultas de historial a celdas de las cuatro hojas sin fallos; 55 hojas candidatas fuera del piloto inspeccionadas en lectura, con 21 120 valores canónicos y 785 otros. No se garantizan máximos históricos ni se importaron datos o escribieron hojas. `sudo` interactivo necesario para migrar la base existente.

## 2026-11-03 10:46 -05:00 Corrección del script de migración (PEN-24)

Estado: corregido; ejecución de migración pendiente.
Evidencia: usuario reportó respaldo creado y error de permiso al leer SQL como `postgres`; el script ahora redirige el SQL leído por el usuario a `psql`. `bash -n` y `git diff --check` aprobados. No se afirma ejecución de la migración.

## 2026-11-03 10:47 -05:00 Migración PostgreSQL aplicada (PEN-24)

Estado: terminada según salida aportada por el usuario; inicialización pendiente.
Evidencia: script informó respaldo creado e índice legible, `BEGIN`, dos `CREATE TABLE`, `COMMIT` y listado de las cuatro tablas de `galp_servicios`. No se probó restauración completa ni conexión propia, y no se importaron IDs ni se escribieron hojas.

## 2026-11-03 11:00 -05:00 Importación y simulación de IDs (PEN-24)

Estado: implementación probada; usuario de aplicación e importación real pendientes de acceso sudo.
Cambios: importación repetible que valida relaciones, workspace y versiones; CLI DRY_RUN con proyección en memoria; reservas deshabilitadas por defecto; script para rol PostgreSQL de permisos limitados. No se habilitaron escrituras en Smartsheet.
Evidencia: 233 pruebas aprobadas, Ruff y formato; GET reales confirmaron workspace, 19 IDs y sus relaciones. Respaldo previo a 002 restaurado en instancia PostgreSQL temporal: dos tablas originales presentes. Sin prueba de restauración de un respaldo posterior a 002. `sudo -n` requiere autenticación; no se creó rol ni se inicializó la base real.

## 2026-11-03 11:02 -05:00 Importación del piloto a PostgreSQL (PEN-24)

Estado: importación terminada; generación automática y escrituras remotas deshabilitadas.
Evidencia: usuario creó rol `galp_ids`; conexión confirmó ausencia de superusuario, creación de roles, bases y replicación, y ausencia de DELETE sobre asignaciones. Dos ejecuciones de importación: 19 asignaciones confirmadas, 12 secuencias, 19 eventos de inicialización, sin IDs duplicados. DRY_RUN: 19 ya estables, sin cambios. Reserva histórica incompleta; no hay garantía sobre números eliminados antes del inventario. Sin escrituras en Smartsheet.
Configuración: se detectó `APP_READ_ONLY=false` en configuración local y se cambió a `true` conforme a la instrucción del usuario; no había servidor en 8710 ni archivo de puerto activo.

## 2026-11-03 11:15 -05:00 Simulación de tareas nuevas (PEN-24)

Estado: implementada en solo lectura; integración de escritura pendiente.
Cambios: DRY_RUN proyecta ID cuando la fórmula de tarea está pendiente, reutiliza reservas por fila y exige padre confirmado en Smartsheet y PostgreSQL; discrepancias en referencias o fórmula se reportan. Prioridad incremental y política histórica propuesta en SPEC-ID01 y README.
Evidencia: 11 pruebas específicas y 234 de backend aprobadas, Ruff y formato correctos; DRY_RUN real leyó 19 IDs ya estables. Sin reservas nuevas ni escrituras en Smartsheet.

## 2026-11-03 11:55 -05:00 Coordinación de IDs y recuperación (PEN-24)

Estado: coordinador probado con adaptador simulado; escritura real bloqueada.
Cambios: confirmación idempotente auditada, migración 003 preparada y coordinador con verificación de workspace, lista de hojas, fórmula y reserva; relee tras respuesta incierta. Falta adaptador remoto con escritura condicional atómica comprobada y aplicar 003.
Evidencia: 15 pruebas específicas aprobadas con PostgreSQL temporal, incluyendo concurrencia, fallos de red y recuperación; Ruff y formato correctos. Ninguna escritura en Smartsheet ni migración de la base real.

## 2026-11-04 11:37 -05:00 Integración HTTP del ID Manager (PEN-24)

Estado: consultas y simulación operativas; escritura real y procesador de escritura pendientes.
Cambios: seis endpoints autenticados; monitor opcional de simulación con bloqueo PostgreSQL; adaptador, política configurable y prueba manual preparados con barreras de solo lectura. SQL 003 y script con respaldo y restauración preparados; falta sudo interactivo para aplicarlos. Sin prueba E2E de escritura ni OAuth (PEN-08). Riesgo residual de edición externa simultánea en Smartsheet.
Evidencia: consultas HTTP y `/docs` reales, 19 IDs confirmados, 12 secuencias y 19 eventos. Monitor temporal activo en solo lectura revisó 19 IDs estables y se detuvo correctamente. Sin escrituras en Smartsheet ni aplicación de 003.

## 2026-11-04 12:14 -05:00 Política anual de IDs (PEN-24)

Estado: implementada y probada; reservas automáticas y escrituras reales deshabilitadas.
Cambios: ámbito por empresa, cliente y año de `Date Received`; inicio 001 para años nuevos desde 2027, secuencias existentes preservadas, tareas y solicitudes por padre. Sin inicio implícito para ámbito histórico sin secuencia; fechas tomadas del valor ISO de Smartsheet (PY-21, SM-03).
Evidencia: 289 pruebas backend aprobadas, Ruff y formato correctos; DRY_RUN real reconoció 19 IDs estables. Base real: 19 asignaciones, 12 secuencias, 19 eventos; migración 003 pendiente. Sin escritura en Smartsheet. Historial de filas eliminadas previo a la adopción sigue incompleto.

## 2026-11-04 12:17 -05:00 Preparación del procesador secuencial (PEN-24)

Estado: reglas de procesamiento probadas, ejecución real bloqueada por OAuth y autorización.
Cambios: los candidatos se ordenan por dependencia, el DRY_RUN detecta proyectos sin fórmula y usa la política histórica, y la prueba manual rechaza escrituras mientras falte OAuth. No se conecta el procesador de escritura ni se habilita el modo de escritura.
Evidencia: 289 pruebas backend aprobadas con Smartsheet simulado, PostgreSQL temporal, Ruff y formato. DRY_RUN real de lectura: 19 IDs estables. Sin nuevas reservas ni escrituras en Smartsheet.

## 2026-11-03 18:31 -05:00 Calles de St. Johns y lugares censales (PEN-40)

Estado: terminada.
Pedido: el usuario vio limitada la información del mapa en St. Johns County. La documentación de mapas sólo cubría Broward, Palm Beach, Martin y Miami-Dade.
Hallazgos (GET reales sin sesión): FDOT y FDACS sí responden en St. Johns (condado 78, Distrito 2, DOR 65), pero la LRS no trae calles locales y la capa 7 de `Admin_Boundaries` hacía pasar lugares censales (Nocatee, World Golf Village; `CLASSFP` U2) por ciudades. El condado publica `Road/MapServer/36` con `MAINTENANCE` (MJ-SJ-01 a MJ-SJ-10).
Cambios: `services/county_roads.py` (adaptador M5), `gis/layers.stjohns_roads`, `gis_stjohns_roads_url`, `MapLocation.place`, ciudad sólo con `CLASSFP` C1, catálogo de fuentes en `services/map_sources.py`; SPEC-B14, REQUERIMIENTOS y `future_docs/MAPAS_JURISDICCION_PARCELAS.md` actualizados.
Evidencia: ver RESULTADOS de la misma hora. Modo solo lectura sin cambios; sin escrituras en Smartsheet.

## 2026-11-03 19:09 -05:00 Calles por jurisdicción y permisos (PEN-41)

Estado: terminada.
Pedido: el usuario mostró capturas de Google Earth (trazo por CR 210 W hacia Harbor Chase of Beach Walk) y del iMAP del condado: ni el GIS ni el tasador colorean las calles por responsable ni dicen qué permiso pedir. Después pidió separar en condado, village, city y Estado.
Cambios: `GET /api/map/streets` y `GET /api/map/trace/streets` (`services/county_streets.py`, `services/trace_streets.py`), adaptador con rectángulo y `classify`, `valid_trace_path` y `trace_rules.kept_groups` reutilizables; `MapLocation.municipality_type` y autoridades `TOWN` y `VILLAGE` desde `LSAD`; el condado se nombra "X County". SPEC-B14, REQUERIMIENTOS y MJ-SJ-11 actualizados.
Evidencia: ver RESULTADOS de la misma hora. Modo solo lectura sin cambios.

## 2026-11-04 15:29 -05:00 Escritura controlada y procesador del ID Manager (PEN-24)

Estado: implementado y probado sin escrituras reales; prueba real preparada, pendiente de autorización.
Pedido: continuar el ID Manager: conector conectado al coordinador, recuperación, procesador periódico deshabilitado, endpoints de Swagger y prueba integral sin escrituras. El usuario confirmó que la migración 003 está aplicada y que OAuth no es requisito del piloto.
Cambios: `runtime.py` con barreras y ensamblaje; prueba manual sin bloqueo OAuth y reutilizable desde `POST /rows/assign`; procesador con tope por ciclo, resultados por fila y ciclo a demanda con bloqueo global; `GET /audit` y `GET /recovery`; Stable ID sin registro en PostgreSQL ahora es conflicto (ID-27); DRY_RUN en orden de fórmula (ID-28). Riesgo de numeración por fórmulas que cuentan filas documentado para decisión (ID-31).
Evidencia: ver RESULTADOS de la misma hora. Sin escrituras en Smartsheet ni cambios en PostgreSQL real; `APP_READ_ONLY=true`.

## 2026-11-04 16:36 -05:00 Numeración desde Smartsheet y primera escritura real (PEN-24)

Estado: terminado para el piloto; activación permanente del procesador pendiente de decisión del usuario.
Pedido: el usuario indicó que todo el piloto es de prueba y autorizó ediciones; pidió conservar los IDs, evitar conflictos, que Smartsheet genere la numeración y que lo que no tenga rastro se cree o registre en la base.
Cambios: reserva con número preferido de la fórmula, ámbito sin rastro desde 1, registro de Stable ID existente, restauración de Stable vaciado, ID confirmado permanente, `Reference` vacía aceptada, acción `pending_data` y campo `renumbered` (SPEC-ID01 ID-32 a ID-35).
Evidencia: ver RESULTADOS de la misma hora. Escrituras sólo en la columna Stable ID de cuatro filas de Pruebas; `backend/.env` sin cambios y en solo lectura.

## 2026-11-04 16:48 -05:00 Activación del procesador automático de IDs (PEN-24)

Estado: configurado; pendiente de reinicio del backend por el usuario.
Pedido: el usuario decidió activar el procesador tal como está; nadie usará el panel por ahora y la separación de `APP_READ_ONLY` se revisará al final.
Cambios: `backend/.env` con `APP_READ_ONLY=false`, `IDS_WRITES_ENABLED`, `IDS_TRANSITION_APPROVED`, `IDS_PROCESSOR_WRITES_ENABLED` e `IDS_MONITOR_ENABLED` en `true`; intervalo 60 s y máximo 5 filas por ciclo. AGENTS.md y SPEC-ID01 ID-36 actualizados.
Evidencia: `Settings` lee las cuatro barreras activas. Sin escrituras nuevas en Smartsheet al configurar.

## 2026-11-04 16:56 -05:00 Selectores de Linked Tracking por cliente (PEN-24, SPEC-B16)

Estado: backend implementado y probado; hoja catálogo y desplegable vinculado pendientes de autorización y prueba en la interfaz.
Pedido: que Customer determine qué proyectos se pueden elegir en Linked Tracking, priorizando capacidades nativas y conservando históricos.
Hallazgos: desplegables vinculados nativos con filtro estático de una condición; dependientes por fila "In Planning"; formularios y Dynamic View no cambian opciones por fila; Customer tiene 11 clientes y Linked Tracking ya es desplegable estático con dos históricos.
Cambios: opciones de desplegable en `RawColumn`; `catalog_rules`, `project_catalog`, `catalog_sync`, rutas `/api/catalogs`; ajuste `APP_PROJECT_CATALOG_SHEET`; sincronización opcional al final del ciclo del procesador.
Evidencia: ver RESULTADOS de la misma hora. Sin escrituras en Smartsheet.

## 2026-11-04 17:00 -05:00 Procesador automático verificado (PEN-24)

Estado: en operación en Pruebas.
Pedido: el usuario reinició el servidor y pidió probarlo.
Evidencia: ver RESULTADOS de la misma hora. El procesador asignó sin intervención la fila de Records creada por el usuario (`KMV-CC-26-720-01-R1`); no hubo conflictos ni escrituras fuera de la columna Stable ID.

## 2026-11-04 17:07 -05:00 Hoja catálogo creada y sincronizada (PEN-24, SPEC-B16)

Estado: catálogo en operación; vínculo del desplegable pendiente de configuración manual en la interfaz.
Pedido: el usuario autorizó crear todo lo necesario para el selector de Linked Tracking.
Cambios: hoja catálogo en Pruebas, `APP_PROJECT_CATALOG_SHEET` en `.env`, orden por cliente tras sincronizar.
Evidencia: ver RESULTADOS de la misma hora. Sin cambios en Proyectos, Tareas, Records, Revisiones ni PostgreSQL.

## 2026-11-04 17:24 -05:00 Selector de Linked Tracking en operación (PEN-24, SPEC-B16)

Estado: en operación en Pruebas; comprobación visual del filtrado pendiente del usuario.
Pedido: el usuario vinculó el desplegable y autorizó crear lo necesario para probar.
Cambios: fila de prueba `PRUEBA - catálogo automático` en Proyectos (Pruebas), identificable y desechable; consume `KMV-OT-26-002`.
Evidencia: ver RESULTADOS de la misma hora.

## 2026-11-04 17:31 -05:00 Prueba visual del selector de Linked Tracking (PEN-24, SPEC-B16)

Estado: comportamiento esperado; resaltado en rojo pendiente de configurar en la interfaz.
Pedido: el usuario eligió un proyecto CC en una fila BS y pidió marcarlo en rojo.
Evidencia: fórmula `ERROR: DIFFERENT CUSTOMER` en la fila 4 y `other_customer` en `/api/catalogs/linked-tracking` (sólo lecturas). Sin escrituras.

## 2026-11-04 19:33 -05:00 Puesta al día del equipo Windows (PEN-24)

Estado: terminada.
Pedido: el usuario pidió `git pull`, retomar y hacer desde el equipo Windows todo lo posible; actualizó el `.env` de este equipo.
Hallazgos: el `.env` de Windows tiene las barreras del ID Manager y la hoja catálogo, pero este equipo no tiene PostgreSQL (B-16). Varias líneas de REQUERIMIENTOS, AGENTS y `servicios/ids/README.md` seguían describiendo el ID Manager sin escrituras ni OAuth resuelto.
Cambios: dependencias del entorno local; B-16; estado de PEN-06 y PEN-24 y resumen de pendientes; estado en AGENTS; README del servicio con la regla de un solo procesador; SPEC-B16 LB-15.
Evidencia: ver RESULTADOS de la misma hora. Sin escrituras en Smartsheet ni en PostgreSQL.

## 2026-11-05 00:09 -05:00 Resaltado en rojo de Linked Tracking (PEN-24, SPEC-B16)

Estado: terminada.
Pedido: crear en la interfaz el formato condicional del error de cliente (LB-14).
Cambios: el usuario creó la regla en Proyectos (Piloto) con condición en `Control Linked Tracking`, tras corregir la columna de la condición (había elegido Linked Tracking). SPEC-B16 LB-16, REQUERIMIENTOS y SBD-14 actualizados.
Evidencia: confirmación del usuario de que funciona; no se volvió a leer la hoja. Sin escrituras del servicio.

## 2026-11-10 10:00 -05:00 ID Manager sobre Presentable (PEN-24)

Estado: código y pruebas listos; reinicio a 001 pendiente de ejecución por el usuario (sudo).
Pedido: trabajar sólo en Presentable, olvidar las hojas anteriores, tolerar cambios de nombre o carpeta, sin IDs propios para filas hijas y renumerar los ejemplos desde 001. El usuario aclaró que las filas hijas llevan el mismo ID que su madre.
Cambios: `parent_id` en filas; `pilot.py` con Presentable y consulta en cada llamada; madres numeradas, hijas con el ID de su madre (`child_fill`), catálogo sólo con madres y empresa por defecto; conflicto anticipado para IDs ya registrados; `servicios/ids/reiniciar_registro.py`.
Evidencia: ver RESULTADOS de la misma hora. Sin escrituras.

## 2026-11-10 10:07 -05:00 Reinicio a 001 en Presentable (PEN-24)

Estado: preparado; falta encender el backend para asignar.
Pedido: renumerar el ejemplo de Presentable desde 001 olvidando las hojas anteriores.
Cambios: el usuario reinició el registro con sudo; luego se vaciaron los Stable IDs de Presentable, se limpió el catálogo y se agregó `Control Linked Tracking`.
Evidencia: ver RESULTADOS de la misma hora.

## 2026-11-10 10:14 -05:00 Ejemplo de Presentable desde 001 (PEN-24)

Estado: IDs y catálogo terminados; vínculo del desplegable y regla roja pendientes en la interfaz.
Evidencia: ver RESULTADOS de la misma hora. Hallazgo: el desplegable de Presentable es una lista fija copiada, no vinculada.

## 2026-11-10 10:20 -05:00 Desplegable de Presentable vinculado (PEN-24, SPEC-B16)

Estado: terminado; regla roja pendiente de confirmar por el usuario.
Evidencia: ver RESULTADOS de la misma hora. Sin escrituras del servicio.

## 2026-11-10 10:52 -05:00 Flujo madre/hija comprobado en Presentable (PEN-24)

Estado: terminado.
Pedido: el usuario pidió confirmar y probar el flujo de crear madre, insertar hija e indentar.
Evidencia: ver RESULTADOS de la misma hora. Quedan tres filas `PRUEBA` en Presentable; el ID `KMV-BS-26-003` queda consumido.

## 2026-11-10 11:38 -05:00 Madres copiadas reciben el siguiente número (PEN-24)

Estado: implementado y probado con simulación; pendiente la prueba en vivo del usuario.
Pedido: que copiar y pegar una madre continúe la numeración sin repetir IDs.
Cambios: `update_stable_id_once` con valor esperado; detección `renumber_copy` en el DRY_RUN; `IdConnector.renumber_copy`; procesador y recuperación (SPEC-ID01 ID-42).
Evidencia: ver RESULTADOS de la misma hora.

## 2026-11-10 12:26 -05:00 Copia en vivo y reacción en segundos (PEN-24)

Estado: terminado; pendiente que el usuario mida el tiempo con una nueva copia.
Pedido: reaccionar al instante al copiar y pegar una madre.
Cambios: consulta de versión entre ciclos y ciclo inmediato tras escribir (SPEC-ID01 ID-43); `IDS_MONITOR_POLL_SECONDS`.
Evidencia: ver RESULTADOS de la misma hora.

## 2026-11-10 12:47 -05:00 Reportes de Presentable (PEN-42)

Estado: terminado; filtros deducidos pendientes de confirmar por el usuario.
Pedido: reportes por persona (todo el equipo), MOT y paquetes de Carlos y German, invoices y All Records Request, enlazados a Presentable.
Cambios: cuatro reportes en `Pruebas/Producto` y columna `Invoice Status` en Presentable. Todo en Pruebas.
Evidencia: ver RESULTADOS de la misma hora.

## 2026-11-10 12:52 -05:00 Hojas de soporte movidas a Producto (PEN-24, PEN-42)

Estado: terminado.
Pedido: el usuario renombró Presentable a `PROJECT KMV` y los reportes (All Records Request, Invoices, MOT y Paquetes, Permitting) y pidió traer el catálogo y la lista de contactos a la carpeta.
Cambios: `Catálogo de Proyectos (Piloto)` (8048198976491396) y `Contact List` (8285254227021700) movidos a `Pruebas/Producto`; se movieron en lugar de copiarse para conservar sus IDs.
Evidencia: las tres hojas en `Pruebas/Producto`; referencias `Directorio Correo`, `Directorio Nombre` y `Directorio Activo` de PROJECT KMV en estado OK; desplegable Linked Tracking con las opciones del catálogo; correos de Designer1 resueltos en 4 de 4 filas. El ID Manager identifica la hoja por ID (5254686035890052), así que el cambio de nombre no lo afecta.

## 2026-11-10 13:06 -05:00 Lista de clientes para el desplegable Customer (PEN-42)

Estado: hoja creada; vínculo del desplegable pendiente en la interfaz.
Pedido: dejar de usar "Others" y elegir el cliente desde una lista mantenida a mano, vinculada de forma nativa.
Cambios: `Customer List` en `Pruebas/Producto` con los 11 clientes actuales, todos activos. Incidente: la primera creación falló al agregar dos columnas con fórmula en una sola solicitud, pero la hoja ya estaba creada; el reintento creó un duplicado vacío (8890058024374148), que se borró tras comprobar que estaba vacío. Las columnas se agregaron de a una.
Evidencia: 11 filas con `Code` calculado, `Active` marcado y `Check` vacío.

## 2026-11-11 09:32 -05:00 Columna Closed dinámica en PROJECT KMV (PEN-27)

Estado: terminado; filtro de la Dynamic View pendiente en la interfaz y clasificación pendiente de aprobación.
Pedido: retomar el trabajo de otro chat (pull) y que la vista de Permitting Team / Permit Coordinator cambie sola según el estado.
Hallazgo: la referencia `Project Status Catalog Closed` no existía; `Closed` quedaba en falso para todo estado.
Cambios: referencia creada por API en PROJECT KMV (Pruebas). Prueba con cambios temporales de `Project Status` en una fila hija vacía, restaurada al final.
Evidencia: cerrados `COMPLETE` y `4. Permit Expired`; abiertos `4. Permit is Required`, `4. Permit Approved` y vacío; tras crear la referencia el cálculo es inmediato.

## 2026-11-11 09:50 -05:00 Email Permitting y aviso de asignación (PEN-42)

Estado: columna creada; automatización pendiente en la interfaz.
Pedido: columna y automatización para Permitting Team, con nombres en inglés.
Cambios: `Email Permitting` en PROJECT KMV (índice 67) con la misma fórmula del Directorio que `Correo Designer1`. Intento de crear la regla desactivada por API: rechazado (422, el método POST no existe); no se creó nada.
Evidencia: en las filas actuales se resuelve el correo de una persona; otras dos quedan vacías por faltar en el Directorio.

## 2026-11-11 12:20 -05:00 Dynamic View KMV - PERMITS filtrada por Closed (PEN-27)

Estado: configurado por el usuario; prueba visual con una fila cerrada pendiente.
Cambios (interfaz, por el usuario): filtro de hoja `Open` en PROJECT KMV (compartido, `Closed` sin marcar) y `Settings > General > Restrict view by sheet filter` de la vista KMV - PERMITS apuntando a ese filtro. Automatizaciones `DV | New Task Designer1`, `Designer2` y `Permitting Team` creadas por el usuario, desactivadas al revisarlas.
Evidencia: por API (`include=filterDefinitions`) el filtro `Open` es SHARED, AND, `Closed` IS_UNCHECKED. Hallazgo: el filtro de filas de Dynamic View no está en `View Display` ni en `Details Panel`, sino en `General` y se basa en un filtro compartido de la hoja.

## 2026-11-11 16:18 -05:00 Revisión de Project Status Catalog y Closed en PROJECT KMV (PEN-27)

Estado: Dynamic View KMV - PERMITS comprobada por el usuario (la fila cerrada desaparece); revisión sólo con GET, sin escrituras.
Evidencia: catálogo `Project Status Catalog` (6541648290074500) con 61 estados, sin repetidos ni espacios sobrantes, compartido sólo con su propietario. PROJECT KMV: `Phase` y `Closed` son fórmulas de columna con `@row` (cada fila depende sólo de su propio `Project Status`); las 3 referencias al catálogo en estado OK; filtro `Open` SHARED, `Closed` IS_UNCHECKED, sin incluir madres. Las 60 opciones reales de `Project Status` están en el catálogo; las 9 opciones separadoras (`----`) no, y quedan abiertas; `4. Permit-Awaiting Payment` está en el catálogo pero no en el desplegable. Fila hija con `COMPLETE` marcada como cerrada y su madre abierta: cada fila se filtra por separado. Automatizaciones `DV | New Task` (Designer1, Designer2, Permitting Team) ahora activas. Del equipo de Permitting Team, 6 de 13 opciones tienen correo activo en Contact List.
Pendiente: los reportes de PEN-42 siguen filtrando con la lista `APP_CLOSED_STATUSES` y no coinciden con `Closed` (cambiarlos a `Closed` sin marcar en el Report Builder); `Phase` vacía para estados sin número; aprobación de la clasificación (PEN-27); correos faltantes del directorio; opcional: vincular el desplegable `Project Status` al catálogo para mantener una sola lista.

## 2026-11-11 16:45 -05:00 Project Status vinculado al catálogo y cierre de sesión (PEN-27, PEN-43, PEN-44)

Estado: PEN-27 en curso; PEN-43 propuesta en espera del reparto de estados; PEN-44 consulta respondida sin decisión.
Cambios: el usuario vinculó `Project Status` de PROJECT KMV a `Project Status Catalog` / `Status` (sin filtro, "Limit to list values only") y quitó del catálogo `4. Permit-Awaiting Payment`. Backend detenido a pedido del usuario (puerto 8710 libre); lo encenderá él desde su terminal. Docs: PEN-27 con hecho y faltantes, nuevas PEN-43 y PEN-44, resumen del backlog y estado de AGENTS.md.
Evidencia (sólo GET): columna `Project Status` con 60 opciones iguales a los 60 estados del catálogo, `validation` true y sin separadores; valores de las 9 filas conservados y `Closed` coherente (`8. Process completed` marcado).
Siguiente: que el usuario confirme el reparto de estados por equipo y que gane el estado de permisos (PEN-43); después, con autorización expresa, crear casillas y columnas por API.

## 2026-11-11 17:47 -05:00 Capacidad de la hoja maestra (PEN-45)

Estado: consulta respondida; decisión pendiente del usuario.
Evidencia: límites oficiales de Smartsheet (500 000 celdas, 20 000 filas, 400 columnas; reportes hasta 50 000 filas). PROJECT KMV tiene 139 columnas (lectura por API de esta sesión): unas 3 597 filas como máximo. Con 3 000 filas por año, un año ocupa el 83 %. Recomendación registrada en PEN-45: hoja activa más archivo por año.

## 2026-11-12 12:14 -05:00 Decisión: una maestra por año (PEN-45)

Estado: decidido por el usuario; falta planificar e implementar.
Cambios: PEN-45 con la decisión y la lista de tareas (regla de ubicación por `Date Received`, creación anual, ID Manager con varias maestras, `Control Linked Tracking` contra `Project List`, capacidad).
Hallazgo: el repositorio git local tiene 7 objetos vacíos, entre ellos el commit de HEAD (`67bc4fa`, del 2026-11-11 19:09, ya enviado a origin), por un apagado inesperado del equipo; los archivos de trabajo están intactos. No se reparó sin autorización del usuario.

## 2026-11-12 13:30 -05:00 Reparación de git y conversaciones copiadas a Obs (PEN-46)

Estado: implementado y probado con simulación; falta la migración 004 (sudo, la ejecuta el usuario) y la prueba real en PROJECT KMV.
Git: 7 objetos vacíos movidos a un respaldo fuera del repositorio, `git fetch origin` los recuperó y `git fsck` quedó limpio; HEAD `67bc4fa` sano.
Cambios: SPEC-B17; `services/obs/` (reglas, registro y paso del procesador); lectura de conversaciones y escrituras de celda y comentario en el cliente; `last_obs_sync` en `/api/ids/status`; migración `004_obs_comentario.sql` y `aplicar_migracion_004.sh`; `APP_OBS_*` en configuración y `.env.example`; `APP_OBS_SYNC_ENABLED=true` en `.env` por autorización del usuario.
Evidencia: 335 pruebas aprobadas, Ruff y formato correctos; vista previa real sólo con GET (7 filas vigentes con comentarios). Hallazgo: la API lista conversaciones de filas borradas; se filtran con la lista de filas vigentes.

## 2026-11-12 14:41 -05:00 Prueba real de Obs (PEN-46)

Estado: en uso en Pruebas.
Cambios: el usuario aplicó la migración 004 y reinició el backend. PEN-46, SPEC-B17, RESULTADOS y AGENTS.md actualizados.
Evidencia: primera pasada con 61 comentarios copiados en 7 filas de PROJECT KMV y 0 errores; la pasada siguiente no escribió nada; `obs_comentario` con 61 registros; `Obs` leído por API con el texto previo conservado.
Siguiente: el usuario revisa la hoja y limpia los `Obs` con chats de prueba; después PEN-43 (reparto de estados) o PEN-45 (maestras por año).

## 2026-11-12 15:02 -05:00 Títulos de sección `**` en Obs (PEN-46)

Estado: implementado y probado con simulación; falta la prueba real con un chat `**`.
Consulta: `** Renewal` en una fila de PROJECT KMV no lo escribió el servicio; el historial de la celda muestra que se escribió a mano el 2026-11-10 y el servicio sólo agregó las líneas `11.12` y `11.11` encima. En el reporte Tracker 2026 - KMV, 79 de 265 `Obs` tienen `**`, en 76 en la primera línea (lectura por API).
Cambios: SPEC-B17 OB-04, OB-16 y CA-08; `rules.compose` reemplaza `daily_entries` y `merge` (aplica los comentarios uno a uno); pruebas nuevas.
Evidencia: 337 pruebas aprobadas, Ruff y formato correctos; backend recargado sin errores.

## 2026-11-12 15:20 -05:00 Prueba real de títulos `**` y filtro por cliente (PEN-46, PEN-44)

Estado: títulos `**` en uso en Pruebas; guía de filtro por cliente entregada, sin cambios en Smartsheet.
Evidencia: el usuario reinició el backend y escribió un chat `**` y otro normal; la API muestra `Obs` con el título arriba, el mensaje debajo y la sección anterior separada por una línea en blanco. PROJECT KMV: `Customer` desplegable con 11 opciones; un filtro compartido (`Open`).
Siguiente: el usuario arma los filtros por cliente y las Dynamic Views; PEN-43 y PEN-45.

## 2026-11-12 16:05 -05:00 Columnas de contactos para la Dynamic View de clientes (PEN-44)

Estado: columnas y fórmula creadas en Pruebas; falta que el usuario cargue correos reales y configure la vista.
Decisión del usuario: Dynamic View restringida por contactos para clientes y un solo reporte para enviar Excel a pedido, cambiando el `Customer Code`. Todo lo que se cree en Smartsheet va en inglés.
Cambios (API, autorizado por el usuario, hojas comprobadas en Pruebas): `Client Contacts` en `Customer List`; referencias `Customer List Customer` y `Customer List Client Contacts`; `Client Access` con fórmula `INDEX`/`MATCH` en PROJECT KMV (140 columnas). PEN-45 con la capacidad nueva (84 %).
Evidencia: relectura con `level=2`: ambas columnas `MULTI_CONTACT_LIST`, fórmula guardada, 9 filas sin contactos todavía. Automatizaciones leídas: 3 avisos activos en PROJECT KMV, ninguna en `Customer List`; por eso no se probó con correos ficticios.

## 2026-11-12 16:41 -05:00 Separación por cliente: contactos verificados (PEN-44)

Estado: columnas y fórmula funcionando; falta configurar y probar la Dynamic View.
Evidencia (sólo GET, sin imprimir correos): `Customer List` con 2 contactos en BS y 2 en CC; PROJECT KMV: 4 filas BS y 5 filas CC con `Client Access` igual al catálogo; reporte `KMV - Customers` con una sola fuente (PROJECT KMV).
Siguiente: restricción por `Client Access` en la vista de clientes y prueba con otra cuenta.

## 2026-11-12 16:45 -05:00 Vista de clientes sin filtro Open (PEN-44)

Estado: decidido por el usuario.
Cambios: la Dynamic View de clientes sólo se restringe por `Client Access`, sin el filtro compartido `Open` (que oculta las filas con `Closed` marcado); el cliente ve también lo cerrado. PEN-44 actualizada.

## 2026-11-12 16:53 -05:00 Aviso automático al cliente y corrección de New Task Permitting (PEN-44)

Estado: automatizaciones creadas y verificadas; falta la prueba real de envío.
Cambios (conector de Smartsheet, autorizado por el usuario, PROJECT KMV en Pruebas): creada `Client | Status Update` (cambio de `Project Status` a 21 estados del tracker de cliente, condición `Client Access` no vacío, correo en inglés con enlace a la vista de clientes); `DV | New Task Permitting Team` pasa a vigilar `Permitting Team` y `Email Permitting`.
Evidencia: `get_workflows` muestra ambas activas con el árbol esperado; los marcadores `{{Columna}}` quedaron como referencias de columna. Estados tomados del reporte `Tracker 2026 - KMV` (265 filas, 20 estados, 19 en el desplegable; falta `4. Permit-Awaiting Payment`, retirado del catálogo).

## 2026-11-12 17:25 -05:00 Asuntos dinámicos en New Task Designer1 y Designer2 (PEN-44)

Estado: hecho y verificado.
Cambios (conector de Smartsheet, pedido del usuario): asunto `New Task: {Tracking Project} – {Project Name}` en Designer1 y `New Task: {Tracking Project} – {Project Name} – {Agency}` en Designer2; las mismas líneas al inicio del mensaje. Resto del árbol igual.
Evidencia: `get_workflows` muestra ambas activas con los marcadores convertidos en referencias de columna.

## 2026-11-12 17:30 -05:00 Revisión de madres e hijas en PROJECT KMV y requisito de ID por cliente (PEN-47)

Estado: revisión hecha; requisito registrado como PEN-47, pendiente de decisiones.
Evidencia (sólo GET, sin imprimir correos): 12 filas (4 madres, 8 hijas), sin errores de fórmula; ID Manager con 4 `already_stable` y 8 `child_inherited`. Hallazgos en PEN-47: dos hijas de una madre Blue Stream con cliente Hotwire y Crown Castle (heredan ID BS y dan acceso a otro cliente), madre sin nombre, hijas con estados de madre sin `Phase` y un `Linked Tracking` a un ID inexistente de otro cliente.

## 2026-11-12 17:50 -05:00 Tracking Project cambia con el cliente (PEN-47)

Estado: implementado y probado con simulación; falta la migración 005 (sudo, la ejecuta el usuario), el reinicio del backend y la prueba real.
Cambios: SPEC-ID01 ID-44 a ID-48; `services/ids/family.py` y `customer_change.py`; retiro de IDs en `store.py`; acciones `rescope`, `detach_child` y `child_follow`; hija con otro ID toma el de su madre; nota `#internal` y `Linked Tracking` actualizados; `move_row_after` en el cliente; interruptor `IDS_CUSTOMER_CHANGE_ENABLED` (apagado por defecto, activado en `.env`); migración 005 y su script; fórmula `Pending ID` aplicada en PROJECT KMV (la anterior quedó en SPEC-ID01 ID-48).
Evidencia: 342 pruebas aprobadas, Ruff y formato correctos; relectura de la columna `Tracking Project` con la fórmula nueva y valores sin cambios; procesador activo sin errores tras la recarga.

## 2026-11-12 17:58 -05:00 Prueba real: hijas de otro cliente fuera de la jerarquía (PEN-47)

Estado: salida de hijas comprobada; falta el cambio de cliente de una madre.
Evidencia (sólo lectura): las hijas Crown Castle y Hotwire de `KMV-BS-26-008` quedaron como madres con `KMV-CC-26-004` y `KMV-HC-26-001`, nota `#internal` en cada una; `id_retirado` disponible y vacía (migración 005 aplicada); procesador sin errores.

## 2026-11-12 18:04 -05:00 Madre con otro cliente comprobada y notas retiradas (PEN-47)

Estado: PEN-47 comprobada en Pruebas.
Evidencia (lectura por API y PostgreSQL): `KMV-BS-26-008` pasó a `KMV-LP-26-001` con auditoría `retirado`, `reservado` y `confirmado`; las hijas siguieron a su madre (cliente LP e ID nuevo).
Cambios: por pedido del usuario no se escribe nada técnico en la hoja; el servicio ya no deja comentarios `#internal` y se borraron las 3 conversaciones que había creado (filas de `KMV-LP-26-001`, `KMV-CC-26-004` y `KMV-HC-26-001`); relectura sin ninguna. 342 pruebas aprobadas, Ruff y formato correctos.

## 2026-11-12 18:28 -05:00 Prueba real: madre copiada y luego cambiada de cliente (PEN-47)

Estado: correcto según ID-42 e ID-44.
Evidencia (PostgreSQL y API): el usuario copió la madre `KMV-BS-26-009`; la copia recibió `KMV-BS-26-010` (18:21:54 a 18:22:02) porque aún era Blue Stream; al cambiarla a Hotwire se retiró `KMV-BS-26-010` y quedó `KMV-HC-26-002` (18:27:37 a 18:27:45). La captura del usuario era anterior al segundo paso o sin refrescar. Efecto esperado: `KMV-BS-26-010` queda como hueco en la numeración (nunca se reutiliza).

## 2026-11-12 18:32 -05:00 Pending ID inmediato ante IDs que ya no corresponden (PEN-47, ID-49)

Estado: fórmula aplicada en PROJECT KMV; falta que el usuario lo vea en un cambio real.
Cambios: fórmula de `Tracking Project` con comprobación de cliente, de copia (por `Row Order`) y de hija de otro cliente; las hijas muestran el ID de su madre. Fórmula anterior en SPEC-ID01 ID-49.
Evidencia: relectura por API con los 14 valores iguales antes y después y sin errores.

## 2026-11-12 18:36 -05:00 Documentación del estado de PROJECT KMV

Estado: hecho.
Cambios: nuevo `HOJA_PROJECT_KMV.md` (HK-01 a HK-41) con ubicación, catálogos, columnas y fórmulas, automatizaciones, vistas, reportes, lo que hace el servicio, separación por cliente, incoherencias de datos y pendientes; README del backend, AGENTS.md y resumen y estado de PEN-44 en `REQUERIMIENTOS.md` actualizados.
Evidencia (sólo GET): 14 filas (8 madres, 6 hijas), 140 columnas, 8 referencias OK, filtros `Open` y uno personal, catálogos movidos por el usuario a `Producto/List Tools` (Project Status Catalog renombrado a Project Status List) y reportes en `Producto/Reports`.

## 2026-11-12 18:51 -05:00 Análisis de columnas de PROJECT KMV frente a los originales (PEN-45)

Estado: análisis entregado; sin cambios en Smartsheet; falta la decisión del usuario.
Evidencia (sólo GET, conteos sin contenido): originales CC y BS 2026 con 117 columnas, 2 233 y 1 294 filas; 2025 con 2 380 y 1 276; 2024 con 1 378 y 871. Dependencias revisadas: fórmulas de columna, automatizaciones, 5 reportes de `Producto/Reports` y código del backend. 11 columnas sin uso real, 11 de uso mínimo y 6 nuevas por confirmar (detalle en PEN-45).

## 2026-11-12 18:54 -05:00 Documentación al día

Estado: hecho.
Cambios: PEN-45 con la revisión de capacidad (un año no entra con 140 columnas) en su estado y en el resumen del backlog; `HOJA_PROJECT_KMV.md` HK-40 y HK-41 al día; AGENTS.md con el estado de PEN-45 y tres reglas del usuario de esta sesión: todo en inglés en Smartsheet, nada técnico a la vista y commit al terminar cada tarea con push a cargo del usuario.

## 2026-11-12 18:55 -05:00 Consulta: hojas auxiliares para bajar columnas (PEN-45)

Estado: respondida; sin decisión ni cambios en Smartsheet.
Resumen: opciones, costos y recomendación registrados en PEN-45 (quitar columnas primero; Facturación como primera hoja auxiliar si hace falta).

## 2026-11-12 18:59 -05:00 Vista de tabla y hojas a gran escala (PEN-45)

Estado: consulta respondida con la ayuda oficial; sin cambios en Smartsheet.
Resumen en PEN-45: la vista de tabla no amplía el límite; el millón de celdas exige hoja a gran escala (Enterprise), que desactiva grid, automatizaciones y endpoints de la API que usa el servicio. Pista para PEN-43 y SPEC-B16: filtrado dinámico de desplegables vinculados en la vista de tabla, por probar en una copia.

## 2026-11-12 19:00 -05:00 Hoja a gran escala: impacto en la API del servicio (PEN-45)

Estado: consulta respondida; sin cambios.
Evidencia: el cliente implementa `list_columns` con `GET /sheets/{id}/columns` y `get_row` con `GET /sheets/{id}/rows/{rowId}`, los dos no admitidos en hojas a gran escala; búsqueda en `app/`: unas 20 llamadas en 5 módulos. Usuario con plan Enterprise. Registrado en PEN-45 y HK-20.

## 2026-11-12 23:45 -05:00 Consulta: cuántas columnas tener en la maestra (PEN-45)

Estado: recomendación entregada (unas 107 columnas, quitando 33); sin cambios en Smartsheet; falta la decisión del usuario.
Evidencia (sólo GET, desde el equipo Windows): hojas 2026 de Breezeline (38 filas), Lightpath (39), Hotwire (21) y Others (49) que el conteo anterior no incluía; columnas de los 5 reportes de `Producto/Reports`: `Permitting` usa `Runner Pick up` y 9 columnas de días, `Invoices` usa `Aerial`. Detalle en PEN-45.

## 2026-11-13 00:10 -05:00 Consulta: hojas hijas que reciban y devuelvan cambios (PEN-45)

Estado: respondida; sin cambios en Smartsheet ni decisión.
Resumen en PEN-45: ida y vuelta completa no ahorra celdas; diseño en estrella (cada grupo en su hoja, contexto por fórmula en la hija, como mucho una columna resumen en la maestra) y limpiar las 33 columnas primero.

## 2026-11-13 00:30 -05:00 Análisis de uso de columnas con todos los clientes (PEN-45)

Estado: análisis entregado en `ANALISIS_COLUMNAS_KMV.md`; sin cambios en Smartsheet; el usuario decide antes de quitar nada.
Evidencia (sólo GET, sólo conteos, script temporal fuera del repo con el cliente del backend): 12 hojas originales (2025: 3 938 filas con datos; 2026: 3 634 al 12-nov, 1 423 madres y 2 211 hijas), 140 columnas de PROJECT KMV con fórmulas, 5 reportes, 6 automatizaciones y búsqueda en el código del backend (`Project Number`, `Frozen Number` y `Designers List` no se usan). El usuario indicó que el metraje lo llena diseño, o facturación si los jefes lo deciden.

## 2026-11-13 09:10 -05:00 Verificación del análisis de columnas desde el equipo Linux (PEN-45)

Estado: verificado; sin cambios en Smartsheet.
Cambios: `git pull` de 3 commits del equipo Windows (f2760c2, ea63cac, effb687); AC-27 y AC-28 en `ANALISIS_COLUMNAS_KMV.md`; PEN-45 marca como superado el análisis del 2026-11-12 18:51; HK-20 y AGENTS.md con las cifras de los 6 clientes.
Evidencia (sólo GET, conteos): 12 hojas originales 2025 y 2026 (2025: 3 939 filas; 2026: 3 638, 1 427 madres y 2 211 hijas); porcentajes de 10 columnas iguales al documento salvo `Aerial` 2025 (ceros); alcance de los reportes `Permitting` y `MOT y Paquetes` leído con `include=scope`: PROJECT KMV.

## 2026-11-13 09:25 -05:00 Columnas sin uso real en 2026 y propuesta de Records aparte (PEN-45)

Estado: medición y opinión entregadas; sin cambios en Smartsheet; falta la decisión del usuario.
Evidencia (sólo GET, conteos): 2026 de CC, BS y Others, 3 552 filas reales; la fila 1 de cada hoja es de ejemplo (114 a 117 columnas llenas) y se excluyó; 9 columnas sin ningún valor real. Detalle en AC-29 a AC-32.
- Propuesta adicional del usuario (2026-11-13 09:25): Facturación en hoja aparte con un aviso en la maestra; registrada en AC-33 y AC-34.

## 2026-11-13 09:50 -05:00 Hoja de trabajo nueva y hojas hijas (PEN-48, PEN-49)

Estado: pendientes registrados; plan propuesto; sin cambios en Smartsheet ni en el servicio.
Evidencia (sólo GET): copia `PROJECT KMV 1.0.0` en Pruebas con 140 columnas, 14 filas y los mismos Stable IDs; faltan 2 automatizaciones de `LT Records`; 68 comentarios copiados con ids nuevos (la original tiene 113 en 50 filas, contando filas borradas). Las de uso mínimo se quedan por ahora (decisión del usuario).

## 2026-11-13 09:59 -05:00 Hoja maestra trasladada a PROJECT KMV 1.0.0 (PEN-48)

Estado: hecho en el servicio; falta que el usuario arranque el backend y apunte reportes y vistas a la copia.
Cambios: `IDS_MASTER_SHEET_ID` (SPEC-ID01 ID-50), `services/ids/rehome.py`, `servicios/ids/mover_hoja_maestra.py`, 4 pruebas nuevas; backend detenido por el asistente; traslado con respaldo `~/galp_backups/mover_hoja_20261113_095906.json`; `.env` con la hoja nueva. PEN-49: `Designer2` pasa a Records; se suman `Date Received` y `Record # Days`.
Evidencia: 346 pruebas aprobadas, Ruff y formato correctos; base con 8 asignaciones en la copia y 7 en la anterior, 68 comentarios marcados; simulación del procesador sobre la copia sin pendientes; Obs sin pendientes.

## 2026-11-13 10:10 -05:00 Hoja hija de Records (PEN-49, SPEC-B18)

Estado: implementada y activada en `.env`; falta reiniciar el backend y la prueba real del usuario.
Cambios (autorizados por el usuario): hoja `Records Requests` en `Pruebas/Producto/PROJECT KMV` y casilla `Records Needed` en la maestra, creadas por API; SPEC-B18; `services/records/`; paso aislado en el procesador; `last_records_sync`; `APP_RECORDS_SYNC_ENABLED` y `APP_RECORDS_SHEET_ID` en `.env`.
Evidencia: 352 pruebas aprobadas, Ruff y formato correctos; relectura de la hoja nueva; vista previa real sin escrituras (14 filas, ninguna marcada). El backend arrancado por el usuario sobre PROJECT KMV 1.0.0 respondió sin errores: 8 `already_stable`, 6 `child_inherited`, Obs y catálogo sin pendientes (PEN-48 comprobada en vivo).
- Consulta (2026-11-13 10:13): quitar las columnas de Records de la maestra; dependencias y orden registrados en PEN-49.

## 2026-11-13 10:20 -05:00 Prueba real de la hoja hija de Records (PEN-49)

Estado: correcta; Records en uso en Pruebas.
Evidencia (sólo lectura): 9 filas marcadas, 9 filas en `Records Requests` enlazadas por `Master Row`, sin duplicados; contexto igual a la maestra en las 9; el usuario llenó datos de Records en 4 filas de la hoja hija; procesador sin errores.

## 2026-11-13 10:26 -05:00 Migración de datos de Records a la hoja hija (PEN-49)

Estado: hecha; falta la confirmación del usuario para borrar las 14 columnas de Records de la maestra.
Evidencia: 4 filas (KMV-CC-26-001 hija, KMV-CC-26-002 madre y 2 hijas) marcadas por API; el procesador creó sus 4 filas en `Records Requests` en menos de un minuto con los datos iguales (`Designer2`, `LT Records`, `Records Status`, `Record Box`); la hoja hija tiene 13 filas.

## 2026-11-13 10:48 -05:00 Columnas de Records y de numeración provisional borradas (PEN-49, PEN-45)

Estado: hecho; `Designer2` y `Email Designer2` se quedan por ahora; el usuario revisará las 4 sin uso restantes.
Evidencia: 14 columnas borradas por API en PROJECT KMV 1.0.0 (Pruebas); 122 columnas; automatizaciones activas sin cambios; IDs y fórmulas sin errores; un `assign_failed` pasajero (hoja cambiada durante la lectura) y el ciclo siguiente correcto.

## 2026-11-13 10:55 -05:00 Revisión de facturación antes de diseñar su hoja hija (PEN-49)

Estado: revisión entregada; sin cambios en Smartsheet.
Evidencia (sólo GET): columnas, fórmulas y automatizaciones de PROJECT KMV 1.0.0 y de los originales CC y BS 2026; formato condicional aplicado por fila y paleta de `/serverinfo`; columnas del reporte Invoices. Detalle en PEN-49.

## 2026-11-13 11:36 -05:00 Facturación en los originales: fórmulas, colores y estado (PEN-49)

Estado: análisis entregado; sin cambios; el usuario revisará las columnas.
Evidencia (sólo GET, todas las filas de CC y BS 2026, sólo conteos y fórmulas normalizadas): fórmula de celda de `Invoice # Days`; formato condicional por fila deducido del formato aplicado; cruce de estado y etapa de facturación. Detalle en PEN-49.

## 2026-11-13 11:44 -05:00 Hoja generadora de facturación identificada (PEN-49)

Estado: análisis entregado; sin cambios.
Evidencia (sólo GET): búsqueda en las 132 hojas y los reportes de la cuenta; alcance y columnas de 4 reportes `Generator`; filas de BS, CC y Others Generator (todas con `Invoice? GALP` sin marcar); `Payment Request` y `Alerta_factura` sin vínculos.
- Regla del usuario (2026-11-13 11:44): reportes `Generator` y hojas de facturación de producción sólo de lectura; agregada a AGENTS.md.
- Filtro del generador confirmado por el usuario (2026-11-13 11:55) y propuesta de hoja de Facturación registrada en PEN-49.

## 2026-11-13 12:04 -05:00 Hoja hija de Facturación en prueba (PEN-49, SPEC-B19)

Estado: implementada y activada en `.env`; falta reiniciar el backend y la prueba real.
Cambios: `services/childsheets/` (reemplaza `services/records/`), `RawColumn.formula`, `child_syncs` en el procesador, `last_billing_sync`, SPEC-B19, hoja `Billing` creada por API.
Evidencia: 352 pruebas aprobadas; Records en vivo sin errores tras la recarga; vista previa real de Facturación sin escrituras.

## 2026-11-13 12:11 -05:00 Prueba real de la hoja de Facturación (PEN-49)

Estado: correcta; falta reporte para facturación, colores y migración de la maestra.
Evidencia (sólo lectura): 14 filas en `Billing` (8 madres, 6 hijas), contexto y 5 filas con datos de factura iguales a la maestra; `last_billing_sync` y `last_records_sync` en reposo.

## 2026-11-13 12:25 -05:00 Columnas de factura borradas de la maestra (PEN-49, SPEC-B19)

Estado: hecho.
Evidencia: copia en `Billing` comprobada antes de borrar; 9 columnas borradas por API; `Invoice Status` sin fórmula e igual a `Billing` en 14 filas tras dos ciclos; 113 columnas; procesador, Records y Facturación sin errores.

## 2026-11-13 12:34 -05:00 Propuesta: una columna por asignación (PEN-50)

Estado: registrada; sin cambios; falta la decisión del usuario.
Resumen: motivo de las columnas `Email` (avisos sólo a contactos, directorio con `Activo`), propuesta de columnas de contacto con lista fija, migración de nombres a contactos y nombre de `Designer2` en Records.

## 2026-11-13 12:53 -05:00 Designer2 a Records como Permitting Team y limpieza de la maestra (PEN-49, PEN-50)

Estado: hecho.
Cambios (API, autorizado por el usuario): `Designers List` sólo con `Designer1`; 6 columnas borradas de la maestra; en Records, `Designer2` renombrada `Permitting Team` y convertida en contacto, `Email Designer2` borrada; `Designer2` fuera de los valores iniciales de Records en el código.
Evidencia: datos de `Designer2` comprobados en Records antes de borrar; 107 columnas en la maestra; sin errores de fórmula; procesador sin errores; 352 pruebas aprobadas. Avisos `New Task` encontrados apagados desde la interfaz (no por estos cambios).

## 2026-11-13 12:58 -05:00 Record Request Assignment en la maestra (PEN-49, corrección)

Estado: hecho; falta crear en la interfaz el aviso al asignado.
Motivo: el usuario señaló que borrar `Designer2` y llamarlo `Permitting Team` en Records mezclaba dos funciones distintas.
Cambios: columna de contacto `Record Request Assignment` en la maestra con las 4 asignaciones devueltas; Records con la misma columna como contexto bloqueado; disparo de Records por casilla o asignación; contactos leídos y escritos por correo.
Evidencia: 353 pruebas aprobadas; 4 asignaciones iguales en las dos hojas; sin errores en el procesador.

## 2026-11-13 16:15 -05:00 Asignaciones como columnas de contacto (PEN-50)

Estado: hecho; faltan los avisos por proceso.
Cambios: el usuario (interfaz, 16:09) convirtió `Designer1` en `Designers` (contactos múltiples) y `Permitting Team` en contacto, y borró `Email Designer1` y `Email Permitting`. Completado por API: correo de Contact List en las opciones (sólo activos con correo) y 12 filas de texto a contacto; pasada de Billing para `Invoice Status`.
Evidencia: 106 columnas; `Designers` 8 de 18 opciones con correo, `Permitting Team` 7 de 12; 12 filas con contacto y correo; sin celdas con error; Records y Billing sin diferencias (plan en seco); el guardado de las 16:09 no tocó columnas del servicio salvo 9 celdas de `Invoice Status` con la fórmula vieja, corregidas. Los avisos `DV | New Task ...` ya no aparecen en la lista de automatizaciones (dependían de las columnas `Email`).

## 2026-11-13 16:45 -05:00 Records Owner y avisos de asignación (PEN-50, SPEC-B18)

Estado: hecho; quedan observaciones de los avisos para el usuario.
Cambios: el usuario renombró en la maestra `Record Request Assignment` a `Records Owner` y rehízo en la interfaz los avisos de diseño, permisos y Records; el asistente renombró la columna en `Records Requests` por API y actualizó `specs.py`, pruebas y docs.
Evidencia: 353 pruebas aprobadas, Ruff sin observaciones; pasada en seco de Records contra las hojas reales sin diferencias; avisos leídos con el conector (3 de asignación activos más `Client | Status Update`).

## 2026-11-13 17:35 -05:00 Tres columnas menos en la maestra (PEN-45)

Estado: hecho.
Cambios (API, pedido del usuario): borradas `Created`, `Created By` y `Designers List`.
Evidencia: ninguna fórmula, aviso, hoja hija ni código las usaba; 103 columnas; sin celdas con error; Records y Billing sin diferencias (pasada en seco).

## 2026-11-13 18:04 -05:00 Control de tipo frente a jerarquía (PEN-53)

Estado: hecho en PROJECT KMV 1.0.0.
Cambios (API, pedido del usuario): `Control Linked Tracking` marca madres de tipo permiso (`ERROR: PERMIT WITHOUT PROJECT`) e hijas de tipo proyecto (`ERROR: PROJECT AS PERMIT`); fórmula anterior respaldada fuera del repo.
Evidencia: resultado previsto y obtenido: filas 11 y 14 con el error nuevo; las otras 12 con el mismo valor que antes; sin `#UNPARSEABLE`.

## 2026-11-13 18:15 -05:00 Permiso creado en la vista pasa bajo su proyecto (ID-51, PEN-53)

Estado: hecho en el código; falta reiniciar el backend y probarlo en Pruebas.
Cambios: regla ID-51 en `servicios/ids/SPEC.md`; `family.adoptions` y `PERMIT_TYPES`; `read_pilot` lee `Type of Project` y `Linked Tracking` si existen; acción `adopt_permit` planificada antes de reservar número; `customer_change._adopt` relee la fila y la indenta (`move_row_after(..., under=True)`); resultado `adopted` adelanta el ciclo siguiente.
Evidencia: 362 pruebas aprobadas (2 errores pasajeros del PostgreSQL temporal, aprobadas al repetir); plan en seco real sin adopciones pendientes.

## 2026-11-13 18:19 -05:00 SAME PROJECT sólo en madres y horas corregidas (PEN-53)

Estado: hecho.
Cambios: `Control Linked Tracking` da `OK` en una hija cuyo `Linked Tracking` es su propio proyecto (permiso adoptado, ID-51). Se corrigieron las horas de las entradas de hoy desde las 15:25, que se habían anotado estimadas y adelantadas, con la hora real de cada commit.
Evidencia: los 14 valores de control iguales antes y después del cambio.

## 2026-11-13 18:35 -05:00 Primary siempre KMV-P

Estado: hecho en PROJECT KMV 1.0.0.
Cambios (API, pedido del usuario): fórmula de columna `="KMV-P"` en `Primary`, en lugar de una automatización; la automatización que el usuario empezaba a armar no llegó a guardarse.
Evidencia: 14 de 14 filas con `KMV-P`; 103 columnas; automatizaciones sin cambios.

## 2026-11-13 19:00 -05:00 Linked Tracking no indenta: ID-51 inactiva (PEN-53)

Estado: hecho en el código; falta reiniciar el backend.
Motivo: el usuario aclaró que `Linked Tracking` sólo enlaza proyectos anteriores.
Cambios: la adopción lee `Parent Project` (columna inexistente: regla inactiva); pruebas nuevas: `Linked Tracking` nunca adopta y sin la columna no hay adopción; `Control Linked Tracking` vuelve a dar `ERROR: SAME PROJECT` en todas las filas.
Evidencia: 364 pruebas aprobadas; Ruff y formato correctos; valores de control sin cambios salvo filas editadas por el usuario.

## 2026-11-13 21:50 -05:00 Pull en el equipo Windows y medición de la opción sin columna de ID-51 (PEN-53)

Estado: medición entregada; sin cambios en Smartsheet; falta la decisión del usuario entre `Parent Project` y dejar ID-51 inactiva.
Evidencia: tras el pull, 307 pruebas aprobadas y 57 omitidas (necesitan el PostgreSQL del equipo Linux), Ruff y formato correctos. Medición (sólo GET y conteos, script temporal fuera del repo, hojas 2026 de los 6 clientes): 2 208 permisos bajo un proyecto; 96 % con el mismo `Project Name` que su proyecto; sólo 62 % con una única madre de igual `Customer` y `Project Name`; 33 % ambiguos. Detalle en PEN-53. De paso se quitaron dos nombres reales de PEN-53 y uno de `HOJA_PROJECT_KMV.md` (regla de AGENTS.md).

## 2026-11-13 23:06 -05:00 Metraje a Billing y Designers para la vista de diseño (PEN-49, SPEC-B19)

Estado: código y `Billing` listos desde el equipo Windows; falta el push, reiniciar el backend en Linux y borrar el metraje de la maestra.
Cambios: `specs.py` (metraje como copia única, `Designers` como contexto), `sync.py` (varios contactos y `level=2`), `client.py` (`level` en columnas y filas), `mappers.py` (correos de varios contactos); SPEC-B19 FH-04, FH-05, FH-09, CA-05 y CA-06. En `Billing` (API, autorizado): columna `Designers` creada y las 5 de metraje desbloqueadas.
Evidencia: 309 pruebas aprobadas y 57 omitidas (PostgreSQL de Linux), 2 nuevas; Ruff y formato correctos. Lectura real con `level=2`: `Designers` de la maestra es de varios contactos (sin `level` la API la da como texto). Una escritura de prueba de `Designers` en una fila de `Billing`, releída igual; 4 filas de la maestra tienen diseñadores con correo.

## 2026-11-13 23:14 -05:00 Metraje borrado de la maestra y reporte de la vista de diseño (PEN-49)

Estado: hecho en Smartsheet; falta push y reiniciar el backend en Linux.
Cambios (API, autorizado por el usuario): borradas de PROJECT KMV 1.0.0 `Total Footage`, `UG`, `UG + Profile`, `ISP` y `Aerial` (98 columnas); reporte `Design | Status & Footage` (`1499067780910980`) en `Producto/Reports`, fuentes la maestra y `Billing`.
Evidencia (sólo GET antes y después): metraje vacío en las 17 filas de la maestra; ninguna fórmula ni aviso activo lo usaba; los reportes de `Producto/Reports` leen la hoja anterior. Después: maestra 98 columnas y `Billing` 41, ninguna celda con error; plan en seco de `Billing` con el código nuevo: 0 filas nuevas, 3 actualizaciones sólo de `Designers`; reporte con 5 filas (4 de la maestra, 1 de `Billing`).

## 2026-11-13 23:51 -05:00 Columnas de Billing frente a los Generator y momento de facturación (PEN-49)

Estado: análisis entregado; sin cambios en Smartsheet. El asistente subió `207a590` a pedido del usuario; falta reiniciar el backend en Linux con el commit `6931b29` (`Designers` sigue en 1 de 4 filas).
Evidencia (sólo GET y conteos, script temporal fuera del repo): 7 reportes `Generator` (33 a 35 columnas); 30 de las 41 columnas de `Billing` las usa al menos uno; sin `Generator`: las 5 del servicio, `Customer`, `Project Status`, `Invoice? KMV`, `PM Approval Invoice Date`, `Customer invoice?` e `Invoice Paid`. CC y BS 2025 y 2026: secuencia y medianas en PEN-49 y SPEC-B19 FH-10; `Invoice? KMV` va siempre con `Invoice? GALP` y `Customer invoice?` con `Invoice Sent`.

## 2026-11-14 00:15 -05:00 Billing Report (PEN-49, SPEC-B19)

Estado: hecho; falta compartir `Billing` con facturación.
Cambios (API, pedido del usuario): reporte `Billing Report` (`3753732337782660`) en `Producto/Reports` sobre `Billing`, con las columnas y el filtro de los `Generator` (sólo leídos, sin cambios), agrupado por `Customer`.
Evidencia: 30 columnas; 0 filas, igual a las filas de `Billing` que cumplen el filtro. Aclarado al usuario: `Invoice? GALP` está visible en los 7 `Generator` pero siempre vacía por el filtro; `Invoice? KMV` y `Customer invoice?` no están en ninguno.

## 2026-11-14 09:21 -05:00 Pull en el equipo Linux y revisión de lo hecho en Windows (PEN-49, PEN-53)

Estado: revisado y comprobado; falta encender el backend para que `Designers` llegue a `Billing`.
Evidencia: pull de 6 commits (`3618439` a `5f1ac76`). En Linux, 366 pruebas aprobadas sin omitidas (incluidas las 57 que necesitan PostgreSQL), Ruff y formato correctos. En vivo (sólo GET): maestra 98 columnas y 17 filas, `Records Requests` 22 columnas, `Billing` 41; plan en seco de Records sin cambios y de Billing con 3 actualizaciones de `Designers` pendientes (backend apagado); plan de IDs: 9 madres con ID y 6 hijas que heredan.
Cambios: se reemplazaron por roles los nombres reales que quedaban en REQUERIMIENTOS (PEN-42, PEN-51, PEN-52), RESULTADOS y una entrada antigua de la bitácora, y el de una prueba (`test_workload_rules.py`, nombre sintético).

## 2026-11-16 15:13 -05:00 Prototipo del modelo 2.0 en Pruebas (PEN-54)

Estado: hecho en Smartsheet; sin cambios de código por decisión del usuario; el servicio no procesa estas hojas.
Cambios (API, pedido del usuario, sólo en Pruebas): carpeta `Producto/PROJECT KMV 2.0 - Prototype` con `PROJECT KMV 2.0 (Prototype)` (copia de la maestra 1.0.0 sin datos, automatizaciones ni accesos; 70 columnas; `Tracking Project` con formato `KMV-AA-NNN` sin cliente; `Control Linked Tracking` adaptado; 5 referencias a otras hojas recreadas), `Permits (Prototype)` (40 columnas) y `MOT & Packages (Prototype)` (32 columnas); 5 proyectos sintéticos, 3 filas de permisos y 3 de MOT y paquetes escritos por un script puntual del scratchpad. La maestra 1.0.0 sólo se leyó.
Evidencia (lectura posterior): IDs `KMV-26-001` a `KMV-26-005` en madres y heredados en las 5 hijas; `Linked Tracking` de `KMV-26-005` a `KMV-26-001` da `OK`; `Phase`, `Closed` y `Client Access` calculan tras recrear las referencias (las 5 en `OK`); en las hojas de proceso calculan las fórmulas de días (por ejemplo `Process # Days` 20, `Permit - Days in Submitted` 6) y los contactos copiados se ven.
Hallazgo: con un contador por año, 3 dígitos no alcanzan (1 382 proyectos en 2026 en tres clientes); queda por decidir el número de dígitos (PEN-54).

## 2026-11-16 15:32 -05:00 Prototipo 2.0: IDs de 4 dígitos (PEN-54)

Estado: hecho en Smartsheet (sólo hojas del prototipo en Pruebas); sin cambios de código.
Decisión del usuario: un contador por año con 4 dígitos fijos, `KMV-AA-NNNN`.
Cambios (API): `Stable Tracking Project` de 10 filas, opciones y valor de `Linked Tracking` en la maestra del prototipo y `Tracking Project` de 3 filas en `Permits (Prototype)` y 3 en `MOT & Packages (Prototype)`.
Evidencia (lectura posterior): madres `KMV-26-0001` a `KMV-26-0005`, las 5 hijas heredan el de su madre, `Linked Tracking` de `KMV-26-0005` a `KMV-26-0001` da `OK`, hojas de proceso con los IDs nuevos.

## 2026-11-16 15:48 -05:00 Historial de celdas en hojas 2026 y LT de vuelta en el prototipo (PEN-54)

Estado: hecho; queda la consulta del usuario sobre `Designer2`.
Evidencia (sólo GET): valores de las 6 hojas `Engineering Plan` 2026 e historial de celdas de 21 filas creadas desde octubre (7 madres con `LT` y su hija, 6 madres `Miscellaneous`, 7 hijas `Line` con `Designer2`). Todo lo escribe a mano la coordinadora de proyectos; las automatizaciones de esas hojas son sólo avisos. `LT` de la madre se escribe junto con `PM Approval Date` y la creación de la hija; `Designer2` guarda personas de permisos (36 % de los `Permit`, 15 % de las `Line`). Detalle en PEN-54.
Cambios (API, sólo prototipo en Pruebas): `LT` y `Process # Days` (fórmula de la maestra) de vuelta en `PROJECT KMV 2.0 (Prototype)`, 72 columnas; `LT` en `KMV-26-0001` y `KMV-26-0002` (`Process # Days` 18 y 13).

## 2026-11-16 16:00 -05:00 Prototipo 2.0: Records, Billing, cancelación y cambio de tipo (PEN-54)

Estado: hecho en Smartsheet (sólo hojas del prototipo en Pruebas); sin cambios de código. Falta en la interfaz el tachado de `CANCELLED` en `Permits` y `MOT & Packages`.
Decisiones del usuario: las hijas no se borran, se cancelan con `CANCELLED`; si cambia el tipo, la fila se mueve a la otra hoja de proceso.
Cambios (API): copias sin datos de `Records Requests` y `Billing` en la carpeta del prototipo (22 y 41 columnas); `Master Row` oculta en `Permits` y `MOT & Packages`; `CANCELLED` en `Permit Status`; hijas de la maestra con los datos del proyecto; `Records Needed` y `Records Owner` en `KMV-26-0003`; un permiso cancelado en `KMV-26-0002`; 11 filas en `Billing`, 1 en Records, 1 más en `Permits`; `Invoice Status` devuelto a las 11 filas de la maestra. Las hojas en uso (1.0.0, Records, Billing) sólo se leyeron.
Evidencia (lectura posterior): maestra 72 columnas y 11 filas; `Permits` 4 filas, `MOT & Packages` 3, `Billing` 11, Records 1, todas con `Master Row` apuntando a la fila correcta (mismo ID y agencia); `Invoice Status` `NOT INVOICED`; `Record # Days` calcula; `Designers` copiado en `Billing`.

## 2026-11-16 16:12 -05:00 Miscellaneous y Line: asignación y paso a Permits (PEN-54)

Estado: hecho (análisis y ejemplo en el prototipo); reglas anotadas en PEN-54.
Evidencia (sólo GET sobre las 6 hojas 2026 e historial de 7 hijas `Line`): `Miscellaneous` es madre en 425 de 429 casos, con persona de permisos o de diseño; `Line` sin asignar en 303 de 879, 289 de ellas `NO PERMIT REQUIRED` (la coordinadora las crea así en 5 de 7).
Cambios (API, sólo prototipo): hija `Line` en `NO PERMIT REQUIRED` bajo `KMV-26-0001` y su fila en `Billing (Prototype)`; no entra a `Permits`.

## 2026-11-16 16:23 -05:00 Prototipo 2.0: Parent Project y reportes para las vistas (PEN-54)

Estado: hecho en Smartsheet (sólo prototipo en Pruebas); las Dynamic Views las arma el usuario. Sigue el servicio (código).
Cambios (API y conector de Smartsheet): `Parent Project` en la maestra del prototipo (73 columnas); `Control Linked Tracking` sin error para permisos con `Parent Project`; contexto de `Permits` y `MOT & Packages` como listas; carpeta `Reports` con 6 reportes `KMV 2.0 | ...` (Coordinator, Design, Permits, MOT & Packages, Records, Billing).
Evidencia (lectura de los reportes): 12, 10 (5 de la maestra y 5 de `Billing`), 5 (4 de `Permits` y 1 madre `Miscellaneous`), 3, 1 y 12 filas, las esperadas por sus filtros.
# 2026-11-16 16:32 America/Lima — PEN-55

- Estado: en curso. Primera copia independiente de la API GIS en `servicios/gis`; el panel todavía usa la API anterior. Sin cambios en Smartsheet.
- Evidencia: 2 pruebas del servicio con fuentes sin consultar; Ruff check y format correctos. Falta migrar y conectar el frontend y retirar la copia antigua después de validar el flujo.

# 2026-11-16 16:35 America/Lima — PEN-55 proyecto independiente

- Estado: en curso. Creado `../gis_permisos` con backend GIS, copia del frontend y ruta inicial al mapa; `.env` copiados por solicitud del usuario y excluidos de Git. El panel original no se cambió.
- Evidencia: backend nuevo instalado en su propio entorno; 2 pruebas y Ruff correctos. Compilación del frontend correcta con dependencias copiadas localmente; `npm ci` no terminó. Queda depurar el frontend y validar el flujo completo antes de retirar la implementación anterior.

# 2026-11-16 16:42 America/Lima — PEN-55 panel de permisos

- Estado: en curso. Copiados al proyecto vecino el backend del panel y la navegación completa, con proxy separado para GIS. El procesador de IDs de la copia está desactivado; la consola original no se modifica.
- Evidencia: sin pruebas ni arranque de servicios por solicitud expresa del usuario. Se mantienen copias durante la separación; queda retirar código anterior sin afectar la consola.

# 2026-11-16 16:49 America/Lima — PEN-55 retiro del panel y GIS

- Estado: código retirado de este proyecto a pedido del usuario. El frontend, mapa y gestión de permisos están en `../gis_permisos`; aquí quedan el procesador, catálogo y sus dependencias comunes.
- Evidencia: revisión de dependencias por lectura. No se ejecutaron pruebas ni se arrancó el backend por pedido del usuario; el funcionamiento posterior no está verificado.

# 2026-11-17 15:22 America/Lima — PEN-55 separación de backends

- Estado: en curso. Se retiraron del backend del panel vecino la copia de GIS, el procesador de IDs, hojas hijas, Obs y rutas administrativas; se conserva GIS en su backend propio. En este proyecto se retiraron los módulos de asociaciones exclusivos del panel.
- Evidencia: inspección de imports y rutas mediante lectura. Sin pruebas ni arranque por solicitud del usuario. Quedan pendientes la adaptación E2E y el encaminamiento de GIS para el frontend compilado.


## 2026-11-16 16:41 -05:00 Servicio de la maestra 2.0: IDs por año, Permits, MOT & Packages, herencia y listas (PEN-54, SPEC-B20)

Estado: hecho y probado; el backend en uso sigue con la 1.0.0 (pasarlo a la 2.0 es decisión del usuario, SPEC-B20 HP-10). Pendientes: mover la fila al cambiar el tipo (HP-08), tachado de `CANCELLED` en las hojas de proceso y las vistas.
Cambios (código, pedido del usuario: la coordinadora sólo usará vistas): formato `KMV-AA-NNNN` sin cliente con `IDS_PROJECT_FORMAT=year` (ID-52); permisos de primer nivel sin número hasta su `Parent Project` (ID-53); listas `Parent Project` y `Linked Tracking` al día (ID-54); hojas de proceso con pedido por valor, contexto del proyecto, resumen sólo a hijas y cancelación (SPEC-B20); herencia de celdas vacías en la maestra (HP-07); escrituras de estructura del cliente en un módulo aparte. La 1.0.0 no cambia (valores por defecto).
Evidencia: 383 pruebas aprobadas, Ruff y formato correctos; en vivo sobre el prototipo en Pruebas con variables del proceso (sin tocar `backend/.env`): IDs del prototipo registrados, proyecto nuevo `KMV-26-0006`, permiso y MOT de primer nivel con `Parent Project` movidos bajo `KMV-26-0003` con su ID y sus datos, y sus filas en `Billing`, `Permits` y `MOT & Packages`; ciclos siguientes sin cambios (detalle en RESULTADOS).

## 2026-11-16 16:50 -05:00 Backend pasado a la maestra 2.0 del prototipo (PEN-54, SPEC-B20 HP-10)

Estado: hecho en la configuración; falta que el usuario reinicie el backend.
Cambios (`backend/.env`, no versionado, a pedido del usuario): `IDS_MASTER_SHEET_ID`, `APP_RECORDS_SHEET_ID` y `APP_BILLING_SHEET_ID` a las hojas del prototipo; `IDS_PROJECT_FORMAT=year`, `IDS_PROJECT_OPTIONS_ENABLED`, `APP_INHERIT_ENABLED`, `Permits` y `MOT & Packages` activos; `APP_PROJECT_CATALOG_SHEET` vacío (el catálogo sirve a la 1.0.0). El usuario ya había pegado el bloque al final: se quitaron los duplicados y los valores de la 1.0.0 quedaron comentados al final para volver. El token no se leyó ni se mostró.
Evidencia: configuración leída por la aplicación con esos valores; plan en seco con ella: 6 proyectos con ID y 9 hijas heredadas; pasos activos herencia, Records, Billing, `Permits`, `MOT & Packages` y listas.

## 2026-11-16 16:55 -05:00 Guía de vistas de la 2.0 (PEN-54)

Estado: hecho (documento); las vistas las arma el usuario.
Cambios: `backend/docs/VISTAS_KMV_2.0.md` con las vistas de coordinación (proyectos y permisos), diseño, permisos, MOT y paquetes, Records y facturación: tabla de 6 a 9 columnas, filtros guardados, formularios y paneles de detalle por secciones con lo copiado en sólo lectura.

## 2026-11-16 17:09 -05:00 Guía de vistas con los nombres reales de la pantalla (PEN-54)

Estado: hecho; copia en la carpeta compartida del usuario.
Cambios: `VISTAS_KMV_2.0.md` reescrita según las capturas del usuario: pestañas `General`, `View Display`, `Details Panel` (con `Field Logic`) y `Sharing`; al agregar una fila se abre el mismo `Details Panel` vacío (no hay formulario aparte), así que cada panel pone primero lo que se escribe al crear y usa `Field Logic` para mostrar el resto cuando hace falta.

## 2026-11-16 17:38 -05:00 Records exige agencia (PEN-54, SPEC-B18 RH-03b)

Estado: hecho; el backend encendido necesita reiniciarse para tomar el cambio.
Decisión del usuario: Records siempre se pide a una agencia. Datos 2026 (sólo GET): el trabajo de Records estuvo en hijas con agencia.
Cambios: `RECORDS` pide la fila sólo con `Agency` además de `Records Needed` o `Records Owner`; pruebas aisladas del formato de ID del `.env` local; guía de vistas con Records en el panel de `PERMITS INTAKE`.
Evidencia: 182 pruebas aprobadas, Ruff correcto (detalle en RESULTADOS).

## 2026-11-16 17:56 -05:00 Hoja Design Tickets para el DT Owner (PEN-54, SPEC-B20 HP-14)

Estado: hecho; falta reiniciar el backend (también para el cambio de Records con agencia).
Cambios (pedido del usuario): `DESIGN_TICKETS` en `services/childsheets/specs.py` y su paso; hoja `Design Tickets (Prototype)` y reporte `KMV 2.0 | Design Tickets` en Pruebas; `Design Ticket` y `Mile Post` bloqueadas en la maestra del prototipo; `backend/.env` con `APP_DESIGN_TICKETS_SYNC_ENABLED` y su hoja (token sin leer); guía de vistas con la sección 7.
Evidencia: 183 pruebas aprobadas (detalle en RESULTADOS).

## 2026-11-16 18:35 -05:00 Metraje de vuelta en la maestra y vista de diseño sin duplicados (PEN-54, SPEC-B19 FH-05b)

Estado: hecho; falta reiniciar el backend (también para Records con agencia y `Design Tickets`).
Decisión del usuario: el metraje lo llena diseño y facturación sólo lo consulta.
Cambios: `BILLING` copia el metraje como contexto; en el prototipo, metraje en la maestra (78 columnas) con el valor existente pasado desde `Billing`, bloqueado en `Billing`; `Tracking Project` normal en `Billing` y `Permits` del prototipo; reporte `KMV 2.0 | Design Projects`; guía de vistas sección 2 rehecha. El reporte `KMV 2.0 | Design` queda obsoleto (no se borró).
Evidencia: 183 pruebas aprobadas; reportes leídos (detalle en RESULTADOS).

## 2026-11-16 18:38 -05:00 Reporte KMV 2.0 | Design borrado (PEN-54)

Estado: hecho a pedido del usuario (no tenía vistas encima).
Cambios: borrado el reporte `KMV 2.0 | Design` (`5398000605286276`) de la carpeta `Reports` del prototipo; lo reemplaza `KMV 2.0 | Design Projects`.
Evidencia: la carpeta lista 7 reportes: Billing, Coordinator, Design Projects, Design Tickets, MOT & Packages, Permits y Records.

## 2026-11-16 18:56 -05:00 Records Status por proyecto para la vista de diseño (PEN-54, SPEC-B18 RH-03c)

Estado: hecho en la maestra del prototipo; falta que el usuario agregue la columna al reporte `KMV 2.0 | Design Projects` (la API no edita reportes existentes).
Cambios: columna `Records Status` con fórmula entre hojas (79 columnas); guía de vistas actualizada.
Evidencia: valores comprobados en vivo (detalle en RESULTADOS).

## 2026-11-16 19:10 -05:00 Revisiones sólo cuando hacen falta en la vista de permisos (PEN-54, SPEC-B20 HP-15)

Estado: hecho en `Permits (Prototype)`; falta agregar `Revision Stage` al reporte `KMV 2.0 | Permits` desde la interfaz.
Cambios: columna `Revision Stage` (lista con fórmula, 43 columnas); guía de vistas con los campos en inglés (sin nombres de grupo en español en `Field Logic`) y cuatro reglas para permisos.
Evidencia: valores comprobados en vivo (detalle en RESULTADOS).

## 2026-11-16 19:14 -05:00 Documento único de la versión 2.0 (PEN-54)

Estado: hecho.
Cambios (pedido del usuario: un md actual para no saturar la memoria): `backend/docs/KMV_2.0.md` (K2-xx) con el estado vigente de la 2.0: hojas e IDs, flujo de la coordinadora, qué hace el servicio y qué calcula Smartsheet, las 79 columnas de la maestra por grupo, reportes, configuración, pendientes en orden y una sección de opinión. `AGENTS.md` con un párrafo de estado corto que apunta allí (se conserva la nota de PEN-55); índice de `docs/README.md`; PEN-54 marcada como historial.
Evidencia: conteos leídos en vivo (maestra 79 columnas y 15 filas; `Permits` 43; `MOT & Packages` 33; Records 22; `Billing` 42; `Design Tickets` 13).

## 2026-11-16 19:21 -05:00 Obs sólo por conversaciones (PEN-54, SPEC-B17)

Estado: hecho.
Decisión del usuario: `Obs` nunca se edita ni se usa a mano; las notas son conversaciones por fila y el servicio las copia a `Obs`.
Cambios: `Obs` bloqueada en la maestra del prototipo; guía de vistas (VK-09b: `Obs` de sólo lectura y comentarios activados en toda vista) y `KMV_2.0.md` (K2-24b, K2-36, `Obs` entre los resúmenes bloqueados).

## 2026-11-17 15:21 -05:00 Vistas directo sobre sus hojas (PEN-54)

Estado: hecho (documentos).
Decisión del usuario (lo más cómodo y limpio): cada vista va sobre su hoja; sólo la del equipo de permisos sobre el reporte `KMV 2.0 | Permits`. Nombres de vista alineados con los del usuario (`PROJECT KMV 2.0 - PROJECTS`, `- PERMITS`, `- DESIGN`, `- PERMITS TEAM`, etc.).
Cambios: `VISTAS_KMV_2.0.md` (VK-00a a VK-00i y orígenes de cada sección) y `KMV_2.0.md` (K2-60 a K2-63, K2-81).

## 2026-11-17 15:22 -05:00 Guía de vistas: por qué van sobre su hoja y pasos para continuar (PEN-54)

Estado: hecho (documento), a pedido del usuario.
Cambios: `VISTAS_KMV_2.0.md` con VK-00j a VK-00m (las hojas de equipo ya traen copiados los datos del proyecto; reporte sólo para mostrar filas de dos hojas) y VK-00n a VK-00s (pasos para continuar, en orden).

## 2026-11-17 15:27 -05:00 Ninguna vista sobre reporte (PEN-54)

Estado: hecho (documentos).
Decisión del usuario: la vista del equipo de permisos quedó sobre la hoja `Permits` (la armó así); se deja. Sus proyectos `KMV-Miscellaneous` van en una vista aparte sobre la maestra (filtro `Miscellaneous`). Así ninguna vista usa reporte.
Comprobación previa (sólo lectura): las 5 filas de `Permits` coinciden en contexto y estado con la maestra; el reporte `KMV 2.0 | Permits` mostraba 6 filas (5 permisos y 1 proyecto `KMV-Miscellaneous`).
Cambios: `VISTAS_KMV_2.0.md` (VK-00d, VK-00d2, sección 3B, reglas de permisos sin la de proyecto) y `KMV_2.0.md` (K2-60 a K2-63, K2-81).

## 2026-11-17 15:28 -05:00 Hallazgo: comentarios de las hojas de equipo no llegan a Obs (PEN-54)

Estado: anotado como pendiente (K2-85b); sin cambios de código.
Evidencia: `app/services/obs/sync.py` recorre sólo `pilot.SHEETS` (la maestra). Una vista sobre hoja o sobre reporte guarda el comentario en la fila de origen, así que rehacer la vista de permisos sobre el reporte no cambia nada.

## 2026-11-17 15:35 -05:00 Proyectos Miscellaneous en Permits y Linked Tracking en todas las hojas de equipo (PEN-54, SPEC-B20 HP-16, HP-17)

Estado: hecho; falta reiniciar el backend.
Decisiones del usuario: lo de `Miscellaneous` va en la hoja del equipo de permisos aunque se use poco (sin vista aparte); `Linked Tracking` siempre debe estar.
Cambios: `PERMITS` pide fila también para madres `KMV-Miscellaneous` y les devuelve sólo los datos del permiso (`mother_summary`); `Linked Tracking` en el contexto de `Permits`, `MOT & Packages`, Records, `Billing` y `Design Tickets` (en hijas, la del proyecto); columnas creadas en el prototipo; guía de vistas sin la vista `MISC PROJECTS` y con `Linked Tracking` visible en todas.
Evidencia: 185 pruebas aprobadas (detalle en RESULTADOS).

## 2026-11-17 15:44 -05:00 Avance de vistas y backend con el último código (PEN-54)

Estado: en curso (vistas).
Evidencia (sólo GET): backend iniciado a las 15:37, después del último cambio de código (15:35); `Permits` tiene la fila del proyecto `KMV-26-0002` (`KMV-Miscellaneous`); `Linked Tracking` copiado (`Billing`, `KMV-26-0005` → `KMV-26-0001`). Vistas `PROJECTS`, `PERMITS` y `PERMITS TEAM` armadas por el usuario.
Cambios: `VISTAS_KMV_2.0.md` (VK-00t, VK-00u) y `KMV_2.0.md` (K2-80).

## 2026-11-17 15:51 -05:00 Vistas PROJECTS, PERMITS y DESIGN revisadas (PEN-54)

Estado: en curso.
Evidencia (capturas del usuario): `PROJECTS` con 6 proyectos y `PERMITS` con 9 trámites, filtros compartidos aplicados y `Linked Tracking` visible; vista de diseño armada sobre el reporte `KMV 2.0 | Design Projects`, al que le faltan `Records Status` y `Linked Tracking` (se agregan desde la interfaz).
Cambios: `VISTAS_KMV_2.0.md` (VK-00t2).

## 2026-11-17 16:27 -05:00 Vista de MOT y paquetes sólo con lo que se usa (PEN-54)

Estado: hecho (guía y hoja del prototipo).
Evidencia: capturas del usuario de lo que la persona de MOT llena (`/mnt/hgfs/Share/nuevo`); historial 2026 (sólo GET, 12 madres con paquetes): casilla y `Prepare Packages Request` las pone la coordinadora (16 y 8 cambios), estados de paquetes también una automatización.
Cambios: `Row Type` en `MOT & Packages (Prototype)` como lista (`MOT`, `Package`), valores intactos; `VISTAS_KMV_2.0.md` sección 4 rehecha (campos mínimos, `Field Logic` por `Row Type`, automatizaciones sugeridas VK-35b); `KMV_2.0.md` K2-85c.

## 2026-11-17 18:21 -05:00 MOT y paquetes revisados con el historial; paquete por permiso (PEN-54, SPEC-B20 HP-18)

Estado: hecho (código, pruebas y guía); falta que el usuario reinicie el backend y corrija la vista `MOT & PACKAGES`.
Pedido: revisar con el reporte personal original de la persona de MOT y su historial si separar paquetes y MOT en filas estaba bien, y hacerlo posible en todos los aspectos.
Evidencia (sólo GET, fuera de Pruebas sólo lectura): reporte personal 2026 (35 filas); hojas 2026 de Crown Castle, Blue Stream y Others; historial de celdas de las 35 filas y de 17 madres con paquetes. Paquetes en madres y diseño de MOT en hijas `KMV-MOT`, nunca juntos; QC y Completed de paquetes los llena una misma cuenta personal en 15 de 17 proyectos de distintos `Permitting Team`; lo que a las 16:27 se tomó por automatización era esa cuenta.
Cambios: `ChildSpec.second` y `kind` (`rules.py`), `Row Type` con esa regla (`sync.py`), `_mot` y `_mot_row` (`specs.py`): una hija con su propio `Prepare Packages` tiene fila `Package` y nada vuelve a su estado. Docs: SPEC-B20 HP-18, `KMV_2.0.md` K2-05, K2-85c a K2-85e, K2-87; `VISTAS_KMV_2.0.md` VK-00e, VK-00t3, VK-18, VK-31, VK-35, VK-35b; PEN-54. Maestra sin cambios: 79 columnas.

## 2026-11-18 15:19 -05:00 Listas de asignación desde Contact List (SPEC-B20 HP-19, K2-89)

Estado: hecho y apagado; falta que el usuario complete el directorio y lo encienda.
Pedido: usar `Contact List` para controlar `Designers`, `Permitting Team`, `Records Owner` y `DT Owner` sin agregar columnas a la maestra; dejar el directorio ordenado para llenarlo y a todas las personas desactivadas.
Cambios en Smartsheet (sólo `Contact List`, Pruebas, autorizado por el usuario): columnas renombradas a `Name`, `Email`, `Active`; columna nueva `Teams` (lista múltiple); `Teams` sembrado con las listas actuales de la maestra 2.0; una persona que faltaba agregada; `Active` sin marcar en las 30 filas; filas ordenadas por nombre. Dos escrituras sin cambios (misma lista) en `Records Owner` de Records y `Designers` de Billing del prototipo para comprobar el formato.
Cambios en código: `childsheets/contacts.py` (paso `contacts`), `set_contact_options` en `structure.py`, `RawColumn.contacts` y `validation`, variables `APP_CONTACT_OPTIONS_ENABLED` y `APP_CONTACTS_SHEET_ID` (apagado en `.env`), `.env.example`. Docs: SPEC-B20 HP-19, `KMV_2.0.md` K2-89, VISTAS VK-00v, ARQUITECTURA, PEN-50. Maestra sin cambios: 79 columnas.

## 2026-11-18 15:35 -05:00 Columna Check en Contact List (K2-89)

Estado: hecho.
Pedido: ayuda para llenar el directorio sin columnas nuevas en la maestra; en `Contact List` sí.
Cambios (API, sólo `Contact List` en Pruebas): columna fórmula `Check` después de `Active`: vacía si no hay nombre; si no, `Missing email`, `No team`, `Inactive` o `Ready`. Maestra sin cambios: 79 columnas.
Evidencia: relectura: `Contact List` con `Name`, `Email`, `Teams`, `Active`, `Check`; `Check`: `Inactive` 17, `Missing email` 12, vacía 1 (fila sin nombre).

## 2026-11-18 15:50 -05:00 Guía de automatizaciones de la 2.0 (K2-86)

Estado: hecho (guía); las automatizaciones las arma el usuario.
Pedido: un md aparte con las automatizaciones que necesita cada hoja de la 2.0, a partir de las de la 1.0, enviado a la carpeta compartida.
Evidencia (sólo GET, correos ocultos): avisos de `PROJECT KMV 1.0.0` (`DV | New Task Permitting Team`, `DV | New Records Request`, `DV | New Project`, `Client | Status Update`), de las hojas `Engineering Plan` 2026 (sólo `Others` con avisos de asignación activos), de `Invoices (Piloto)` (2 apagados) y de la maestra 2.0 (4 avisos apagados; `DV | New Project` a una persona fija); las de cambio de celda y fecha no salen por API (tomadas de `HOJA_PROJECT_KMV.md` y de la captura del usuario).
Cambios: `backend/docs/AUTOMATIZACIONES_KMV_2.0.md` (AU-xx): reglas, revisión de las 6 ya creadas, automatizaciones por hoja con prioridad, orden y pruebas; VISTAS VK-35b apunta a la guía; `KMV_2.0.md` K2-86; índice `docs/README.md`. Copia en `/mnt/hgfs/Share`.

## 2026-11-18 16:06 -05:00 Automatizaciones de la maestra 2.0 revisadas (K2-86)

Estado: hecho en la maestra (otra sesión, con el conector de Smartsheet); faltan las hojas de equipo.
Evidencia (conector, `get_workflows`, sólo lectura): `PROJECT KMV 2.0 (Prototype)` con 10 flujos apagados: `Auto | Default Engineer` y `Auto | Default Surveyor` (sólo filas nuevas de tipo proyecto), `DV | New Project` (a `Designers`, con ID y tipo), `DV | New Project (ID assigned)`, `Client | Status Update` (21 estados de la 1.0), `AUTO | QC ALERT` y `Auto | QC IN date` (estado `2. Design Needs QC`), `Alert | QC overdue` (2 días después de `QC IN`, 9:00) y las viejas `DV | New Records Request` y `DV | New Task Permitting Team`. Enlaces de vistas todavía de la 1.0.
Cambios: AUTOMATIZACIONES AU-14, AU-15, AU-16 y sección Avance (AU-80 a AU-82); `KMV_2.0.md` K2-87b (vista de clientes de la 2.0). Corrección: la entrada de `Contact List` usaba el ID `K2-88`, ya ocupado; pasa a `K2-89` en todos los docs.

## 2026-11-18 16:25 -05:00 Automatizaciones de Permits (K2-86, AU-20 a AU-23)

Estado: hecho en `Permits (Prototype)` por la otra sesión (conector de Smartsheet); siguen `MOT & Packages`, Records y `Billing`.
Evidencia (conector, `get_workflows`, sólo lectura): 4 flujos apagados: `DV | New Task Permitting Team` (filas nuevas o cambio de `Permitting Team`, a esa columna, 10 campos), `Alert | Permit Needs Revision` (a `Designers`), `Auto | Revision Request Date` (dos caminos: `1st Revision Req` vacía, o `Permit 1st Resubmitted` llena y `2nd Revision Req` vacía) y `Alert | Permit Expiring` (30 días antes de `Permit Expires`, 9:00, sin cerrados ni cancelados, a `Permitting Team` y a la coordinación).
Decisiones del usuario: los avisos de QC van a una persona provisional hasta que la persona de QC tenga correo; la coordinación no entra en QC.
Cambios: AUTOMATIZACIONES AU-15, AU-16, AU-22, AU-23 y AU-83.

## 2026-11-19 18:33 -05:00 Decisiones del chat llevadas a los docs (K2-86, K2-89)

Estado: hecho.
Pedido: documentar también lo conversado (quién crea los flujos, destinatarios de MOT y facturación, alcance de las automatizaciones, alternativas de `Contact List`).
Cambios: AUTOMATIZACIONES AU-00i (alcance: hojas sí, reportes y catálogos no), AU-32, AU-33, AU-36 y AU-50 (destinatarios por rol), AU-81b (una sola sesión crea los flujos; ésta revisa); `KMV_2.0.md` K2-89 (alternativas descartadas). Sin cambios en Smartsheet ni en código.

## 2026-11-19 18:39 -05:00 Quién carga y corrige el metraje (K2-85f)

Estado: hallazgo; falta la decisión del usuario.
Pedido: si la persona de facturación cambia el metraje en `Billing`, avisar a alguien con el valor anterior y el nuevo.
Evidencia (sólo GET, cuentas sin nombre comparadas por resumen, sin correos): historial de `Total Footage`, `UG` y `Aerial` en 14 proyectos 2026 aprobados por el PM (CC y BS): 20 celdas sin historial, 14 con un cambio y 8 con dos; primeras cargas: una cuenta personal 14 y la coordinación 8; correcciones: las 8 de esa cuenta, que también llena `PM Approval Invoice Date` e `Invoice Completed (Galp)` en 4 de 4 filas revisadas.
Cambios: `KMV_2.0.md` K2-85f.

## 2026-11-19 18:56 -05:00 Metraje editable en Billing con aviso de antes y después (SPEC-B19 FH-05c, K2-85f)

Estado: hecho; rige al reiniciar el backend. El correo no se probó en vivo (no se mandaron correos).
Pedido: si facturación cambia el metraje, avisar a las personas que elija el usuario con el valor anterior y el nuevo; la opción que no agrega columnas.
Cambios en código: `childsheets/footage.py` (paso `footage` después de `billing`: gana la hoja que cambió más tarde según el historial de celdas; con `Billing` vacío gana la maestra sin consultar; si gana `Billing`, pasa a la maestra y se manda la fila por correo a `Footage Alerts` de `Contact List`; tope de 10 celdas consultadas por pasada); `billing_spec` en `sync.py` (sin metraje en el contexto de `Billing` cuando el paso está encendido); `read_people` en `contacts.py`; `smartsheet/emails.py` (`send_rows_email`); `APP_FOOTAGE_SYNC_ENABLED` en configuración y `.env.example`. Sin migración de PostgreSQL.
Cambios en Smartsheet (Pruebas): columnas de metraje de `Billing (Prototype)` desbloqueadas; opción `Footage Alerts` en `Teams` de `Contact List`, marcada en la fila del ingeniero (inactiva, como todas). Antes, lectura: 15 filas de `Billing` con el mismo metraje que la maestra (0 celdas distintas).
Docs: SPEC-B19 FH-05c, `KMV_2.0.md` K2-85f y K2-30, VISTAS VK-43 (metraje editable), ARQUITECTURA. Maestra sin cambios: 79 columnas.

## 2026-11-19 18:59 -05:00 Aviso de metraje en las guías (FH-05c)

Estado: hecho.
Cambios: AUTOMATIZACIONES AU-52 (el aviso de metraje lo manda el servicio; no duplicarlo con una automatización de `Billing`); `KMV_2.0.md` K2-89 (`Footage Alerts` en `Teams`). Sin cambios en código ni en Smartsheet.

## 2026-11-22 16:53 -05:00 Revisión de las vistas de la 2.0 con Playwright y correcciones (K2-82)

Estado: hecho.
Pedido: revisar con Playwright la configuración de la 2.0 (vistas, formato condicional, automatizaciones) contra las guías, sólo mirando; después, corregir lo que faltara en restricciones por usuario, `Field Logic` de Records, `Permit Status` y obligatorios. El punto de comentarios en la vista de diseño queda para después, por decisión del usuario.
Evidencia: navegador Playwright con la sesión de la cuenta dueña; cada cambio comprobado tras recargar la configuración de la vista. Columnas por API (sólo GET): maestra 79, `Permits` 44, `MOT & Packages` 34, Records 23, `Billing` 43, `Design Tickets` 14, como en `KMV_2.0.md`. Automatizaciones: maestra 10 y `Permits` 4, todas apagadas; `MOT & Packages`, Records y `Billing`, 0. Sin formato condicional en `Permits` ni en `MOT & Packages`.
Corrección de la revisión: las restricciones por usuario de `Permits (Prototype)`, `Records Requests (Prototype)` y `KMV 2.0 | Design Projects` ya estaban puestas; en la lectura de accesibilidad el desplegable lleva como nombre su primera opción y el valor elegido aparece aparte.
Cambios en Smartsheet (Pruebas, vistas): Records, reglas de `Field Logic` en `Editable` y `Security Key` en la de `PRR`; `PERMITS TEAM`, `Permit Status` visible (puesto 5) y `KMV-Miscellaneous` en la regla `Permit`; `PROJECTS` y `PERMITS`, campos de creación obligatorios. Sin cambios en hojas ni en código. Maestra: 79 columnas.
Docs: VISTAS VK-00t4 (incluye lo que falta), `KMV_2.0.md` K2-82.

## 2026-11-22 18:00 -05:00 Colores de la maestra en las hojas de trabajo de la 2.0 (K2-83, K2-87)

Estado: hecho.
Pedido: que todas las hojas de trabajo tengan las mismas condiciones y colores que la maestra (captura de su formato condicional), y completar con eso lo que faltaba; en `Billing`, que yo tomara la mejor decisión. Decisión del usuario: `Design Tickets` se queda, con su vista por responsable (`DT Owner`).
Evidencia: reglas de la maestra leídas en el cuadro `Conditional Formatting` con Playwright (40 reglas, texto y colores exactos; cerrado con `Cancel`, sin cambios). Reglas creadas con Playwright en el mismo orden, comparadas una por una con lo previsto (condición, valores, destino, fondo, letra, negrita y tachado) antes de aplicar, y otra vez tras guardar y recargar: todas iguales. Columnas por API: `Billing` 43 columnas y 15 filas, y `Design Tickets` 14 columnas y 0 filas, antes y después; valores de las columnas cambiadas idénticos.
Cambios en Smartsheet (Pruebas): formato condicional en `Permits` (20 reglas), `MOT & Packages` (10), `Records Requests` (5 nuevas; la regla lila que ya existía pasó al final), `Billing` (34) y `Design Tickets` (31). Por API: en `Billing`, `Type of Project` y `Project Status` de texto a lista con las opciones de la maestra; en `Design Tickets`, `Project Status`; siguen bloqueadas. Maestra sin cambios: 79 columnas. Sin cambios en código: el servicio escribe esas celdas como texto y no mira el tipo de columna.
Docs: VISTAS VK-60 a VK-65 y VK-00r; `KMV_2.0.md` K2-07, K2-08, K2-83, K2-87 y K2-95.

## 2026-11-22 19:41 -05:00 Avisos de asignación a correos personales (AU-00j)

Estado: hecho (consulta y nota en la guía).
Pedido: si la asignación por columna funciona con personas que tienen hotmail. El usuario aclara que sus automatizaciones ya están en `Unrestricted` y que en la 1.0 cada equipo usaba dos columnas para los avisos.
Evidencia (sólo GET, sin mostrar correos): `Contact List` tiene 8 correos hotmail, 9 de empresa y 13 sin correo; los 4 usuarios de la organización son de empresa. Columnas de asignación de tipo contacto en la maestra (`Designers` de varios contactos, `Permitting Team`, `Records Owner`, `DT Owner`) y en sus copias bloqueadas de `Permits`, `MOT & Packages`, Records, `Billing` y `Design Tickets`. El código del directorio no filtra por dominio. Ayuda de Smartsheet: `Restricted` (por defecto) sólo avisa a quien ve la hoja; `Unrestricted`, a cualquiera si el plan lo permite; no dice si compartir sólo la vista cuenta como compartir la hoja. Maestra sin cambios: 79 columnas.
Corrección: las horas de las dos entradas anteriores del 2026-11-22 estaban adelantadas cinco horas; son 16:53 y 18:00, según sus commits.
Docs: AUTOMATIZACIONES AU-00j; VISTAS VK-00v.

## 2026-11-22 20:47 -05:00 Dynamic Views anteriores a la 2.0: documentadas y borradas (VA-xx)

Estado: hecho, salvo tres vistas que esperan al usuario.
Pedido: documentar en una carpeta las vistas de prueba anteriores a la 2.0 (qué tenía cada una y cómo funcionaba; un MD general y uno por parte), revisar bien las de Blue Stream, Crown Castle y Others, que funcionaban, y después borrarlas, dejando todo lo de la 2.0.
Evidencia (sólo lectura, salvo los borrados): configuración completa de 14 vistas leída en la aplicación de Dynamic View con la sesión de la cuenta dueña (`GET /dynamicview/api/views/{id}?include=config,shares,form,filters` y `sourcemetadata`); personas contadas, sin correos. Enlaces a vistas buscados en las automatizaciones de 140 hojas y en 50 dashboards: 15 enlaces. Las tres vistas de `8. Others - Engineering Plan 2026` las enlazan tres avisos activos de esa hoja de producción, creados el 2026-11-10 por la cuenta dueña; `KMV - Designers` y `KMV - CUSTOMERS` las enlazan avisos de la maestra 2.0 (apagados).
Cambios en Smartsheet: 9 vistas borradas con `Delete View`, comprobando el nombre antes de confirmar: `PROJECT KMV 1.0.0`, `Permisos (piloto pruebas)`, `KMV - PERMITS`, `KMV - RECORDS DV`, `KMV - MP/DT DV`, `Blue Stream - Designers`, `Blue Stream Permit` y las dos de `8. Crown Castle Fiber - Engineering Plan 2026` (estas dos fuera de Pruebas, con el OK expreso del usuario; la hoja no se tocó). Lista releída: quedan 17 de 26. Quedan `KMV - Designers` y `KMV - CUSTOMERS` (2.0) y las tres de Others (esperan confirmación). Ninguna hoja ni automatización modificada; maestra 2.0 sin cambios: 79 columnas.
Docs: carpeta `vistas_anteriores/` (README y 6 archivos, VA-00 a VA-61), índice en `README.md`, HK-04 en `HOJA_PROJECT_KMV.md`.

## 2026-11-22 21:50 -05:00 Lo que faltaba en la 2.0: automatizaciones, vistas y avisos de Pruebas (K2-82, K2-86, K2-87b)

Estado: hecho; todo lo de la 2.0 queda apagado.
Pedido: dejar `8. Others` como está; apagar los avisos de lo que ya no se usa en Pruebas y los de la 2.0; agregar las automatizaciones que faltan y lo que falta en la 2.0.
Evidencia: avisos de las 36 hojas de Pruebas leídos por API (18 activos, ninguno de la 2.0) y releídos tras apagarlos (0 activos). Flujos de las 6 hojas de la 2.0 leídos con `get_workflows` antes de crear (maestra 10 y `Permits` 4, apagados; las otras cuatro sin flujos) y releídos después: todos apagados y con el enlace a su vista de la 2.0. Vistas: cada cambio con el mismo pedido que manda la pantalla de Dynamic View, releído después; la lista quedó en 20 vistas.
Cambios en Smartsheet (Pruebas): 18 avisos apagados (AU-85). 15 flujos nuevos apagados: 7 en `MOT & Packages`, 5 en Records, 2 en `Billing` y 1 en `Design Tickets`; 7 flujos actualizados con el enlace correcto (AU-12, AU-13, AU-14, AU-20, AU-50, AU-51, AU-60) (AU-84). Vistas: 4 renombradas, paneles y tablas de `PROJECTS`, `PERMITS`, `PERMITS TEAM` y `RECORDS` como la guía, y 3 vistas nuevas `BILLING`, `DESIGN TICKETS` y `CUSTOMERS` (VK-00t5). Ninguna hoja ni columna modificada: maestra 2.0 con 79 columnas. `8. Others` sin tocar.
Pendiente del usuario: a quién se comparte cada vista; quién recibe los avisos de MOT y paquetes, diseño de MOT y facturación (hoy la cuenta dueña, provisional); revisar `Automation permissions` en las hojas nuevas antes de encender; si se borran `KMV 2.0 | Records`, `KMV - Designers`, `KMV - CUSTOMERS` y las de `8. Others`.
Docs: AUTOMATIZACIONES AU-84 y AU-85; VISTAS VK-00t5; `KMV_2.0.md` K2-82, K2-86 y K2-87b; `vistas_anteriores/README.md` VA-09.

## 2026-11-22 22:30 -05:00 Destinatario de los avisos de MOT y paquetes (AU-86)

Estado: hecho.
Pedido: los avisos de MOT y paquetes, por ahora sólo a la persona de MOT y paquetes; `Unrestricted` ya lo revisó el usuario; no borrar ninguna vista de la 2.0.
Evidencia: correo de empresa tomado de `Contact List` (sólo GET). Cuatro flujos de `MOT & Packages` actualizados con el conector de Smartsheet (`DV | New Package`, `DV | New MOT`, `Alert | MOT Needs QC`, `Alert | MOT Design Completed`) y releídos por API: un destinatario en cada uno, todos apagados. Sin vistas borradas. Maestra 2.0 sin cambios: 79 columnas.
Docs: AUTOMATIZACIONES AU-00j y AU-86; VISTAS VK-00t5; `vistas_anteriores/README.md` VA-09.

## 2026-11-22 23:12 -05:00 Lista de automatizaciones de la 2.0 y consumo de API (AU-87, K2-96)

Estado: hecho.
Pedido: un MD con todas las automatizaciones creadas y para qué sirven; las alertas son para el ingeniero (más de 1 día en QC y otras); en MOT y paquetes sólo los avisos de asignación; lo demás creado, como ideas; evaluar en API Insights si el consumo de API funciona para la simulación.
Evidencia: flujos leídos con `get_workflows`; `Alert | QC overdue` actualizado de 2 días a 1 y releído (apagado, al ingeniero). API Insights del Admin Center leído con el navegador de la cuenta dueña (sólo lectura; se cerró sin cambios un aviso sobre miembros provisionales): 32 344 llamadas en 30 días, un solo usuario de API; tabla de los 30 endpoints más usados. Límite confirmado en la documentación de Smartsheet: 300 por minuto por token.
Cambios en Smartsheet: sólo `Alert | QC overdue` (1 día). Ninguna vista ni columna; maestra 2.0 con 79 columnas.
Docs: `AUTOMATIZACIONES_2.0_RESUMEN.md` (AR-xx, nuevo, en el índice); AUTOMATIZACIONES AU-87; `KMV_2.0.md` K2-96.

## 2026-11-22 23:25 -05:00 Aviso de metraje al diseñador, la coordinadora y el ingeniero (K2-97, FH-05d)

Estado: hecho en código y en `Contact List`; falta que el usuario reinicie el backend en el equipo Linux para que rija.
Pedido: cuando facturación edite el metraje, el aviso debe llegar directamente al diseñador que lo hizo o al que le tocaba, a la coordinadora y al ingeniero.
Cambios: `services/childsheets/footage.py` suma a los destinatarios los diseñadores de la fila de la maestra (`Designers`), sin repetir correos y aunque no haya directorio, y muestra `Designers` en la fila del correo; pruebas nuevas en `tests/test_footage_sync.py`. En `Contact List` (Pruebas): la coordinadora con `Footage Alerts` y la coordinadora y el ingeniero con `Active`, releído (la lista de contactos del servicio sigue apagada, así que no cambia nada más).
Evidencia: `pytest` 138 aprobadas y 59 omitidas; `ruff check` y `ruff format --check` limpios (calidad/RESULTADOS.md).
Docs: SPEC-B19 FH-05d; AUTOMATIZACIONES AU-52; `AUTOMATIZACIONES_2.0_RESUMEN.md` AR-85; `KMV_2.0.md` K2-97.

## 2026-11-22 23:32 -05:00 Corrección: destinataria del aviso de metraje (K2-97, FH-05d)

Estado: hecho.
Pedido: la persona que pidió el usuario no es la coordinadora sino otra; si no aparece su correo, documentarlo.
Evidencia (lecturas y escritura en `Contact List`, releída): la persona estaba en `Contact List` sin correo; su correo de empresa está en los contactos de la cuenta. Ahora tiene correo, `Footage Alerts` y `Active`. La coordinadora volvió a como estaba antes de la entrada de las 23:25 (sin `Footage Alerts`, `Active` sin marcar). El código no cambia: el aviso va a los diseñadores del proyecto y a `Footage Alerts` (el ingeniero y esa persona).
Docs: SPEC-B19 FH-05d, AUTOMATIZACIONES AU-52, `AUTOMATIZACIONES_2.0_RESUMEN.md` AR-85 y `KMV_2.0.md` K2-97 corregidos.

## 2026-11-23 00:13 -05:00 Registro de eventos y menos llamadas a Smartsheet (SPEC-B21, K2-96d)

Estado: hecho en código; falta que el usuario traiga el código al equipo Linux (o al alojamiento) y reinicie el backend.
Pedido: un endpoint o servicio de registro para saber qué pasa y si hay errores, y mejorar el servicio para muchas filas, escalable y respetando las reglas de desarrollo. Antes preguntó si las automatizaciones estaban completas: sí, las 29 de la guía, apagadas.
Cambios (SDD: spec, código, pruebas, docs): `core/logbook.py` (registro en memoria, oculta tokens y correos); `GET /api/ids/logs` (`api/routes/logs.py`, `models/logs.py`) con el token del ID Manager; el monitor registra con traza el paso que falla y consulta lento tras 2 min sin cambios (`IdlePolling`); `smartsheet/rows.py` lee las filas en un pedido (páginas sólo de respaldo) y saca `list_rows` de `client.py` (296 a 266 líneas); `smartsheet/usage.py` frena a 250 por minuto y cuenta llamadas, 429 y esperas; `services/step_gate.py` salta cada paso de hojas de equipo y `Obs` si sus hojas no cambiaron de versión (forzados cada 600 y 120 s). Configuración nueva en `config.py` y `.env.example`. Ningún archivo pasa de 300 líneas ni función de 60.
Evidencia: 155 pruebas aprobadas y 59 omitidas, ruff limpio; lectura real sólo GET (calidad/RESULTADOS.md). Nada escrito en Smartsheet.
Docs: SPEC-B21 (nuevo, en el índice), ARQUITECTURA, estilos/API, PLAN_CALIDAD, RESULTADOS, `KMV_2.0.md` K2-96d.

## 2026-11-23 01:05 -05:00 Mapa de la 2.0 con diagramas y herramienta de navegador (MP-xx, PW-xx)

Estado: hecho.
Pedido: uno o más MD entendibles con las hojas (principal e hijas), vistas, reportes, automatizaciones y qué depende de la API, y otro con lo que hace la API y el flujo, con diagramas; además, documentar cómo se usó la aplicación con Playwright para que la IA del equipo Linux pueda usarlo como opción con autorización del usuario.
Evidencia (sólo lecturas): hojas, reportes y listas del workspace Pruebas por API; fórmulas entre hojas de la maestra (`Customer List`, `Project Status List`, Records); lista de vistas en la aplicación de Dynamic View. Los cinco diagramas Mermaid se validaron con la librería Mermaid 10.9.1 en una pestaña aparte. Los scripts `dv_list.js` y `dv_dump.js` se probaron contra la cuenta (sólo lectura); el resto, revisión de sintaxis con Node.
Archivos: `backend/docs/mapa_2.0/` (README, HOJAS_Y_PIEZAS, SERVICIO_Y_FLUJO, DIAGRAMAS); `backend/docs/PLAYWRIGHT_SMARTSHEET.md`; `herramientas/smartsheet_ui/` (servidor del navegador sin rutas fijas, perfil fuera del repo, escucha sólo en 127.0.0.1, y scripts de vistas y formato condicional); punteros en AGENTS.md y `backend/docs/README.md`; `node_modules` de la herramienta en `.gitignore`. Nada escrito en Smartsheet.

## 2026-11-23 01:14 -05:00 Una sola vista de Records y diseño ve Records, Design Ticket y Mile Post (VK-00t6)

Estado: hecho; `Record Box` para diseño, por decidir.
Pedido: había dos vistas de Records; dejar una. En la vista de diseño, que los diseñadores vean si llegaron los Records (`Record Box`, el estado o ambos), el `Design Ticket` y el `Mile Post`.
Evidencia: `KMV 2.0 | Records` vacía (sin columnas ni panel, sin compartir) y sin enlaces en las automatizaciones de las 36 hojas de Pruebas; nombre comprobado en pantalla antes de `Delete View`; lista releída. Vista de diseño releída tras guardar.
Cambios en Smartsheet (Pruebas): borrada la vista `KMV 2.0 | Records` (el reporte del mismo nombre se queda). `PROJECT KMV 2.0 - DESIGN`: tabla con `Type of Project`, `Records Status`, `Design Ticket` y `Mile Post` junto al estado; panel con el bloque de sólo lectura de VK-23 (`Tracking Project`, `Project Name`, `Customer`, `Type of Project`, `Date Received`, `Records Status`, `Design Ticket`, `Mile Post`). Maestra sin cambios: 79 columnas.
Docs: VISTAS VK-00t6 y VK-22; `mapa_2.0` MP-42, MP-49 a MP-51 y diagrama MP-D2; `vistas_anteriores/README.md` VA-09.

## 2026-11-23 01:20 -05:00 Una sola vista de clientes e historial de lo borrado (VA-45, VA-70)

Estado: hecho.
Pedido: había dos vistas de clientes; borrar una. Documentar antes todo lo borrado, con lo que tenía, como historial.
Evidencia: `KMV - CUSTOMERS` (1.0, sobre `PROJECT KMV`) ya estaba documentada completa (VA-45); sólo la enlazaban dos avisos `Client | Status Update` apagados de `PROJECT KMV` y `PROJECT KMV 1.0.0` (revisadas las 36 hojas de Pruebas); nombre y origen comprobados en pantalla antes de `Delete View`; lista releída: queda sólo `PROJECT KMV 2.0 - CUSTOMERS`. La configuración de `KMV 2.0 | Records`, leída antes de borrarla, quedó como VA-70.
Cambios en Smartsheet (Pruebas): borrada la vista `KMV - CUSTOMERS`. Maestra 2.0 sin cambios: 79 columnas.
Docs: `vistas_anteriores/kmv_2_0.md` (nuevo, VA-70), VA-08b, VA-08c y VA-45; VISTAS VK-00t6.

## 2026-11-23 01:23 -05:00 Vistas de Others y KMV - Designers borradas (VA-10 a VA-12, VA-41)

Estado: hecho; queda que el usuario apague los tres avisos de `8. Others - Engineering Plan 2026` (hoja de producción, sólo lectura para la IA).
Pedido: borrar las vistas de Others y `KMV - Designers`, documentando antes lo que tenían, y hacer push al final.
Evidencia: configuración releída antes de borrar e igual a la del historial (commit 398cab8); enlaces revisados en las 36 hojas de Pruebas y en la hoja de Others: los tres avisos `DV | Aviso asignacion ...` de Others siguen encendidos; `KMV - Designers` sólo la enlazaban dos avisos apagados de las hojas viejas. Nombre comprobado en pantalla antes de cada `Delete View`; lista releída: quedan las 9 vistas de la 2.0 y 5 de ejemplo.
Cambios en Smartsheet: borradas 4 vistas (`8. Others - Engineering Plan 2026 DESIGNERS`, `... PERMITTING TEAM`, `... RECORDS`, `KMV - Designers`); las personas y grupos que las tenían compartidas pierden el acceso. Ninguna hoja ni automatización modificada; maestra 2.0 con 79 columnas.
Docs: `vistas_anteriores/` VA-09, VA-10 a VA-12 y VA-41; VISTAS VK-00t6.

## 2026-11-23 09:12 -05:00 Revisión del trabajo traído de la otra máquina (21 commits, 1f2e760 a 59305a2)

Estado: revisado; dos observaciones para el usuario.
Pedido: traer los cambios y revisar lo que se hizo en la otra máquina.
Evidencia (equipo Linux): `git pull --ff-only` sin conflictos; 214 pruebas backend aprobadas, ruff y formato correctos; sin correos ni nombres reales en lo agregado; sin IDs repetidos en `KMV_2.0.md`, AUTOMATIZACIONES, VISTAS, SPEC-B19 y SPEC-B20. Código revisado: SPEC-B21 (registro `/api/ids/logs` con tokens y correos ocultos, freno de 250 llamadas por minuto, pasos que se saltan si sus hojas no cambiaron, lectura de la hoja en un solo pedido, consulta lenta en horas quietas) y FH-05d (el aviso de metraje también a los diseñadores de la fila).
Observaciones:
- Los avisos `DV | Aviso asignacion Designer1`, `Designer2` y `Permitting Team` de la hoja de producción `8. Others - Engineering Plan 2026` siguen activos (lectura por API) y enlazan a vistas borradas el 2026-11-23 (VA-15): mandan un enlace roto. Apagarlos o cambiarlos es una escritura en producción que sólo hace el usuario.
- El freno de SPEC-B21 cuenta cada llamada como una; Smartsheet cuenta 10 por cada consulta de historial de celdas (la usa el paso de metraje, hasta 20 por pasada). Con muchos cambios de metraje seguidos se podría llegar al 429; el transporte lo reintenta y lo cuenta.
Sin cambios en código ni en Smartsheet.

## 2026-11-23 23:09 -05:00 Avisos de Others apagados por el usuario (VA-15)

Estado: hecho.
El usuario apagó en `8. Others - Engineering Plan 2026` (producción) los tres avisos `DV | Aviso asignacion ...` que enlazaban a las vistas borradas. Comprobado por API, sólo lectura: 0 avisos encendidos de 5 en esa hoja. Docs: `vistas_anteriores/` VA-09 y VA-15.

## 2026-11-24 00:02 -05:00 Decisiones del usuario: Obs desde Permits y dos personas con el mismo nombre (K2-85b, K2-89)

Estado: anotado; K2-85b pendiente de código.
Decisiones: (1) sólo las conversaciones de `Permits` pasan al `Obs` de la maestra, que es lo que ve el cliente; las de las otras hojas de equipo se quedan en su hoja. (2) En `Contact List`, el mismo nombre con y sin "Jr." son dos personas distintas, no un duplicado.
Consulta sobre `Record Box` (sólo GET): en `8. Crown Castle Fiber - Engineering Plan 2026` la casilla se marca casi siempre cuando el Records ya está resuelto (303 de 1 360 filas con Records: `Received` con `Box`; también `No records` con `Box`) y nunca en `Not Appy`; en `8. Others`, las 11 `Received` tienen `Box`.
Docs: `KMV_2.0.md` K2-85b y K2-89.

## 2026-11-24 00:13 -05:00 Records Status muestra Complete con todo en Box (SPEC-B18 RH-03d, RH-06)

Estado: hecho en Smartsheet; la corrección del servicio rige al reiniciar el backend.
Pedido: que diseño vea cuando el Records ya está todo hecho (casilla `Record Box` de la hoja de Records), con el texto `Complete`, sin columna nueva.
Cambios: en la maestra 2.0, referencia nueva `Records Requests Box` y fórmula de `Records Status` con `Complete` cuando todos los pedidos del proyecto tienen `Record Box` (fórmula anterior guardada en RH-03d); maestra con 79 columnas. En el servicio, `Records Status` deja de copiarse a un pedido nuevo de Records (nacía con el resumen de los pedidos anteriores).
Evidencia: calidad/RESULTADOS.md (prueba que falla y pasa, suite completa y prueba en Pruebas con datos sintéticos, revertida).
Docs: SPEC-B18 RH-03d y RH-06; `KMV_2.0.md` K2-41; VISTAS VK-22; `mapa_2.0` MP-14 y MP-42.

## 2026-11-24 09:27 -05:00 Revisión de lo último de la otra máquina (ae0c261, cf6b4c8, e8659ed)

Estado: revisado, sin observaciones.
Evidencia (equipo Linux): la rama local se había separado del remoto; se rebasó sobre `origin/main`. El commit local de los avisos de `Others` (VA-15b) se descartó porque `ae0c261` ya registra lo mismo en VA-15; la revisión anterior quedó en la bitácora en su orden de hora. 215 pruebas backend aprobadas, ruff y formato correctos; sin correos, nombres ni IDs repetidos en lo nuevo. En Smartsheet (sólo GET): `Records Status` de la maestra con la regla de `Complete` y la referencia `Records Requests Box` (RH-03d), sin errores de fórmula; la maestra sigue con 79 columnas.
Sin cambios en código ni en Smartsheet.

## 2026-11-24 12:37 -05:00 Mapa de la 2.0: Row Type de MOT y paquetes, y alcance de Obs (MP-21b, MP-71b)

Estado: hecho.
Pedido: llevar al mapa la explicación de `Row Type` (para qué sirve y por qué hizo falta) y lo conversado sobre `Obs`, y copiar el mapa a la carpeta compartida.
Cambios: `mapa_2.0/HOJAS_Y_PIEZAS.md` MP-21b; `mapa_2.0/SERVICIO_Y_FLUJO.md` MP-71 (corregido: `Obs` va sin autor, como dice SPEC-B17 OB-03; antes decía "con fecha y autor") y MP-71b; fecha del `README.md` del mapa. Copia de `mapa_2.0/` en `/mnt/hgfs/Share/mapa_2.0`.

## 2026-11-24 17:05 -05:00 Chat de Permits en el Obs de la maestra (SPEC-B17 OB-17, K2-85b)

Estado: hecho en código; rige al reiniciar el backend; sin probar en vivo.
Pedido: programar K2-85b, recordando que las hojas de equipo sólo son un reflejo de la maestra y aplicando un patrón de diseño.
Cambios: `services/obs/sources.py` nuevo con las fuentes de comentarios (`MasterRows`, la maestra; `MirrorRows`, una hoja de equipo traducida a la maestra por `Master Row`: Strategy + Adapter). `obs/sync.py` junta los comentarios de la maestra y de `Permits`, los agrupa por fila de la maestra y escribe `Obs` una sola vez por fila; una hoja de equipo que falla cuenta un error y no frena la maestra (Bulkhead). `obs/store.py` registra cada comentario con la hoja y la fila donde está, en una sola transacción. `ChildSpec.obs` marca qué hoja pasa a `Obs` (sólo `PERMITS`); `team_sheets()` sale de `childsheets/sync.py` y lo usan los pasos y `Obs`. Interruptor `APP_OBS_MIRRORS_ENABLED` (por defecto apagado; encendido en `backend/.env`). Sin migración ni cambios en Smartsheet; la maestra sigue con 79 columnas.
Evidencia: calidad/RESULTADOS.md.
Docs: SPEC-B17 (estado, OB-10, OB-11, OB-13, OB-17, CA-09 a CA-11); `KMV_2.0.md` K2-85b; `patrones/PATRONES.md`; ARQUITECTURA; VISTAS VK-09b; `mapa_2.0` MP-71b y MP-90; copia del mapa y de VISTAS en `/mnt/hgfs/Share`.

## 2026-11-24 17:45 -05:00 Procesador preparado para Railway (PEN-56, SPEC-B22, ADR-B19)

Estado: preparado y configurado en Railway; sin desplegar el código nuevo, sin copiar la base y con el procesador apagado allí.
Pedido: el usuario contrató Railway (plan Hobby) y pidió avanzar "de la forma más escalable considerando que igual haremos cambios", y que se hiciera desde la terminal.
Código:
- Imagen Docker en la raíz del repo, sin secretos (`.dockerignore`).
- Arranque de servidor `app/serve.py`.
- Base por `IDS_DATABASE_URL` (secreta).
- Migraciones automáticas `services/ids/migrations.py`, con registro en la misma transacción.
- Mudanza verificada `services/ids/transfer.py`.
- El monitor ya no se rinde: espera el bloqueo y se reconecta con PostgreSQL (antes una segunda instancia o una caída de la base lo dejaban detenido hasta reiniciar, lo que en un despliegue lo habría apagado).
- Verificación en GitHub Actions.
- Script `servicios/despliegue/variables_railway.py`.
Railway (CLI instalada para el usuario; el usuario inició la sesión en su navegador):
- En el proyecto `KMV`, el servicio `permisos_smartsheet` ya estaba conectado al repo; su despliegue de `c237c26` falló por no tener `Dockerfile`, sin correr nada.
- Se agregó `Postgres`. Un segundo intento de crearla lo bloqueó el control de permisos; no hacía falta, porque el primero la había creado.
- Variables sin el token de Smartsheet y con `IDS_MONITOR_ENABLED=false`.
- Ajustes del servicio: chequeo de salud, reinicio siempre, una réplica, redespliegue sólo con cambios de código.
Evidencia: calidad/RESULTADOS.md (pruebas, corrida sin `.env` y ensayo de la mudanza con los datos reales en una base local descartable, ya borrada).
Pendiente del usuario: push; acceso público de la base para la copia (temporal o permanente, RW-21); cuenta del token (DP-11); límite de gasto. La maestra no cambió (79 columnas).
Docs: SPEC-B22, `DESPLIEGUE_RAILWAY.md`, ADR-B19, PEN-56, B-16, ARQUITECTURA, `servicios/ids/README.md`, AGENTS, mapa MP-77.

## 2026-11-24 17:51 -05:00 Base de IDs en Railway y procesador listo para arrancar allí (PEN-56)

Estado: hecho; el procesador arranca en Railway con el primer despliegue del código (push del usuario), sin comprobar todavía.
Decisiones del usuario (preguntadas con opciones): acceso público a la base sólo para copiar; token de administrador en el servidor (se le ofreció una cuenta sólo de `Pruebas` como opción más segura); aviso de gasto a $8.
Hecho:
- TCP proxy temporal en `Postgres`.
- Copia con `transfer.py`, desde la base del equipo Linux (sólo lectura, backend apagado), con la URL armada en memoria sin imprimirla: `secuencia_id` 6, `estado_inicializacion_id` 1, `asignacion_id` 24, `auditoria_id` 57, `obs_comentario` 142, `id_retirado` 2, huellas iguales.
- `IDS_MONITOR_ENABLED=false` en `backend/.env` del equipo Linux.
- Proxy borrado (0 abiertos).
- Token subido por la entrada estándar y `IDS_MONITOR_ENABLED=true` en el servidor, sin redespliegue.
- Aviso de gasto en $8; consumo hasta ahora $0,0003.
Docs: AGENTS (token y dónde corre el procesador), SPEC-B22 (estado, DP-11, DP-12), `DESPLIEGUE_RAILWAY.md` RW-03 y RW-04, ADR-B19, PEN-56.

## 2026-11-24 18:01 -05:00 Procesador corriendo en Railway (PEN-56)

Estado: en marcha; falta ver una fila nueva numerada desde allí.
Evidencia:
- Push del usuario, despliegue automático del commit `74efda8` en `SUCCESS` (17:53).
- Logs del despliegue (correos tapados al leerlos): "Migraciones aplicadas: ninguna pendiente", Uvicorn arriba y `GET /api/health` 200. Luego lecturas de la maestra, de `Permits`, Records, `Design Tickets` y conversaciones, todas con 200 (modo asignación).
- Sin avisos ni errores, y ninguna escritura: no había filas sin ID ni comentarios nuevos.
- A los 3 minutos, consulta lenta cada 30 s.
- Métricas de 15 minutos: servicio 66 MB, base 110 MB, menos de 0,01 vCPU; unos $2 al mes.
Docs: `DESPLIEGUE_RAILWAY.md` RW-04 a RW-06, SPEC-B22 (estado, DP-20), PEN-56.

## 2026-11-24 18:09 -05:00 Consulta: webhooks de Smartsheet y separar las llamadas (SPEC-B22 DP-13)

Estado: respondido; sin cambios de código ni en Smartsheet.
Pregunta del usuario: si el procesador siempre tiene que preguntar, si Smartsheet puede avisar, si eso daría problemas y si conviene separar las llamadas en un worker o un servicio aparte.
Respuesta: se mantiene la consulta periódica, que es barata, más rápida que los webhooks con su espera de un minuto y no pierde nada si algo falla. Separarla no ahorra llamadas. Los webhooks irían en un receptor público aparte, sin token, si el volumen crece. Recomendado ya: un token propio para el servidor (cupo propio de 300 por minuto, revocable aparte).
Evidencia: documentación oficial de webhooks de Smartsheet (developers.smartsheet.com, leída hoy) y las métricas de Railway (RW-05, RW-13b).
Docs: SPEC-B22 DP-13.

## 2026-11-24 18:13 -05:00 Alcance del repo y webhooks para el servicio (PEN-57, SPEC-B22 DP-13)

Estado: anotado; sin cambios de código ni en Smartsheet.
Decisión del usuario: `gis_permisos`, la gestión de usuarios y todo lo que no sea las hojas y sus Dynamic Views queda obsoleto; se pasará a otra rama de GitHub y esta se queda con el procesador (PEN-57, sin fecha).
Pregunta: si conviene usar webhooks de Smartsheet o crear los nuestros. Respuesta: hoy ninguna función los necesita (detalle en SPEC-B22 DP-13, con cuándo revisarlo).

## 2026-11-24 18:21 -05:00 Prueba en vivo del procesador en Railway (PEN-56, RW-06)

Estado: funciona; con una observación sobre `DT Owner` en un permiso.
Prueba del usuario: proyecto `KMV-P` (fila 16) y permiso `KMV-Permit` (fila 17) en la maestra 2.0 de Pruebas.
Evidencia (logs de Railway y lectura por API, sólo GET, correos tapados):
- Escrituras de 18:16 a 18:19: ID `KMV-26-0007`, el siguiente al registro copiado.
- Listas `Parent Project` y `Linked Tracking` actualizadas.
- Dos filas en `Billing` con `Invoice Status` devuelto.
- Una fila en `Design Tickets`.
- 0 en `Permits` y Records, porque el permiso no tiene `Agency` (regla SPEC-B20 y RH-03).
- Sin avisos ni errores.
Observación: `DT Owner` se llenó en el permiso; el servicio crea la fila de `Design Tickets` para cualquier fila con `DT Owner`, aunque K2-23 lo pone en el proyecto. Se consulta al usuario.
Docs: `DESPLIEGUE_RAILWAY.md` RW-06 y RW-07, SPEC-B22, PEN-56.

## 2026-11-24 18:32 -05:00 Prueba completa en vivo desde Railway, con proyecto de prueba permanente (PEN-56, RW-06b, RW-08)

Estado: hecho; todo funcionó.
Pedido del usuario: revisar por qué no salió el pedido de Records de su prueba, decir qué más faltó y crear un proyecto con subfilas para probar, y mantenerlas.
Diagnóstico de su prueba (sólo lectura): el enlace era la hoja de Records. El permiso (fila 17) no tiene `Agency`, que exigen `Permits` y Records; además, `DT Owner` quedó en el permiso en vez del proyecto.
Prueba propia (escrituras en la maestra 2.0 de Pruebas, autorizadas por el usuario; datos de prueba en inglés):
- Antes de escribir: avisos de las seis hojas apagados (0 encendidos) y cliente `OT-Others`, sin contactos en `Customer List`, para que no lo vea ningún cliente.
- Proyecto creado a las 18:26 (fila 19) y `KMV-26-0008` asignado por Railway a las 18:27.
- Tres trámites sueltos con `Parent Project` (filas 20 a 22): quedaron debajo del proyecto con sus datos heredados a las 18:28.
- Filas creadas: `Permits` 2, Records 1, `Billing` 4, `MOT & Packages` 2, `Design Tickets` 1.
- Comentario en la fila del permiso en `Permits` a las 18:28: llegó al `Obs` de la fila 20 a las 18:31 (OB-17 en vivo).
- Logs de Railway sin avisos ni errores.
Las filas se mantienen como proyecto de prueba permanente.
Docs: `DESPLIEGUE_RAILWAY.md` RW-06b y RW-08.

## 2026-11-24 18:40 -05:00 Documentación de todo lo hecho y preguntado desde antes del despliegue (pedido del usuario)

Estado: hecho; sólo documentación.
Pedido: "documentar todo lo que se hizo y se preguntó desde un poco antes de empezar el despliegue".
Repaso, en orden, con las entradas que ya lo registraban:
- Después de K2-85b (entrada de las 17:05), el usuario hizo push; se comprobó `origin/main` en `c237c26`.
- Entre las 17:05 y las 17:25, sin entrada propia hasta ahora: el usuario contó que pagó Railway (, plan Hobby) y preguntó qué hacer. Se recomendó llevar allí el procesador y su base (K2-91), con dos decisiones previas suyas (token y dónde corre) y un plan por fases. Su servicio de Railway intentó desplegar `c237c26` a las 17:22 y falló, sin correr nada, porque aún no había `Dockerfile`.
- Preparación (17:45), base copiada, token y aviso de gasto (17:51), despliegue (18:01), consulta de webhooks (18:09), alcance PEN-57, prueba del usuario (18:21) y prueba completa propia (18:32): entradas de esas horas.
Puesto al día ahora: lo que decía "falta reiniciar el backend" ya corre en Railway.
- KMV_2.0: K2-72, K2-85b (probado en vivo), K2-91 y K2-98 (resueltos), K2-96d y K2-97.
- SPEC-B17 (OB-17 en vivo), SPEC-B19 y SPEC-B21.
- Mapa: MP-71b, MP-76, MP-77 y MP-05.
- `servicios/ids/README.md` y B-16 (resuelto).
Nuevo:
- K2-99: `DT Owner` en un permiso, decisión pendiente.
- K2-100: pruebas con `OT-Others`, y aviso sobre `KMV-26-0007`, que usa un cliente con contactos.
- AUTOMATIZACIONES AU-07: 0 avisos encendidos de 19.
- VISTAS: antes de compartir la vista de clientes.
- ARQUITECTURA: sección de despliegue.
- `DESPLIEGUE_RAILWAY.md`: RW-07 (pendientes), RW-12 (redesplegar tras cambiar variables), RW-15 (CLI de Railway) y "Preguntas del usuario", RW-50 a RW-58.
- Índice de docs: SPEC-B22 y la guía.
Copias en `/mnt/hgfs/Share`: mapa, VISTAS y AUTOMATIZACIONES. La maestra sigue con 79 columnas.

## 2026-11-24 18:43 -05:00 Consulta: qué pasa si se borran filas (K2-101, MP-92b)

Estado: respondido. Se encontró un defecto; el arreglo propuesto espera la decisión del usuario. Sin cambios de código ni en Smartsheet.
Pregunta del usuario: qué pasa si elimina o borra filas.
Revisado en el código (`childsheets/rules.py` `plan`, `options.py`, `ids/recovery.py`):
- Una fila borrada en la maestra deja sueltas sus filas de equipo, y su ID no se reutiliza.
- Una fila borrada en una hoja de equipo se vuelve a crear vacía, y en la pasada siguiente su resumen vacío borra en la maestra el estado, `Permit #`, las fechas y el costo, `Custom MOT` y `TYPICAL MOT`, `Design Ticket` y `Mile Post`; `Invoice Status` vuelve a `NOT INVOICED`.
Recomendado: cancelar en vez de borrar. Propuesto: al recrear, llenar el resumen desde la maestra y avisar de las filas sueltas.
Docs: `KMV_2.0.md` K2-101; mapa MP-92b (copiado a Share).

## 2026-11-24 18:56 -05:00 Decisión: dejar todo como está mientras se prueba (K2-102, RW-60)

Estado: anotado; sin cambios de código ni en Smartsheet.
Decisión del usuario: el servicio ya funciona, así que mientras se prueba queda como está (K2-99 y el arreglo de K2-101 esperan). Al pasar a producción se borra toda la base.
Respuesta: de acuerdo, con una condición. La base se borra junto con el cambio a la maestra de producción, nunca sola: con la misma maestra, el registro vacío no numera hasta inicializarse y `Obs` volvería a copiar los comentarios viejos. Orden y lista previa en K2-102.
Docs: `KMV_2.0.md` K2-102; `DESPLIEGUE_RAILWAY.md` RW-59 y RW-60.

## 2026-11-24 23:55 -05:00 Design Tickets sólo para la fila del proyecto (K2-99)

Estado: hecho en código; rige en Railway con el despliegue (push).
Decisión del usuario: `Design Tickets` es para la fila del proyecto, como en las hojas originales de Crown Castle; ahí el equipo de permisos registra `Design Ticket` y `Mile Post`.
Cambio: `childsheets/specs.py`, `DESIGN_TICKETS` con regla propia: sólo filas de proyecto con `DT Owner`; un `DT Owner` en un trámite ya no crea otra fila. La fila que creó la prueba de `KMV-26-0007` queda suelta (el servicio no borra). Maestra sin cambios: 79 columnas.
Evidencia: calidad/RESULTADOS.md.
Docs: SPEC-B20 HP-14; `KMV_2.0.md` K2-99; `DESPLIEGUE_RAILWAY.md` RW-07.

## 2026-11-25 00:32 -05:00 Token propio del servidor y push de Design Tickets sólo para proyectos (DP-11, RW-32, K2-99)

Estado: token cambiado por el usuario en el panel de Railway; código de K2-99 subido (se despliega con el push).
Pedido: usar en el servidor un token propio de la misma cuenta (buena práctica: su propio cupo de 300 por minuto y revocable aparte), y subir el arreglo de `Design Tickets` y documentarlo.
Evidencia: el token nuevo se comprobó antes de usarlo, por la entrada estándar y sin mostrarlo ni guardarlo: `GET /users/me` responde 200, misma cuenta que el de `backend/.env`, administrador, valor distinto. La CLI de Railway de esta PC tiene sesión en otra cuenta, sin el proyecto `KMV`: no se tocó nada en Railway desde aquí. El usuario cambió la variable en el panel. El usuario pegó el token en el chat; se le advirtió que queda en el historial de la conversación y que lo más seguro sería generar otro y cargarlo directo en el panel.
Docs: SPEC-B22 DP-11, `DESPLIEGUE_RAILWAY.md` RW-32, AGENTS (dónde vive el token). Ningún valor de token en el repo.

## 2026-11-25 11:52 -05:00 Revisión de lo último de la otra máquina (b779d44, 3763eaa)

Estado: revisado; una precisión en la documentación, sin cambios de código.
Evidencia (equipo Linux):
- Las ramas se habían separado: el commit local de K2-102 se rebasó sobre `origin/main`. La bitácora se resolvió en orden de hora (18:56 antes de 23:55 y 00:32).
- `pytest`: 230 aprobadas; ruff y formato correctos.
- Código de K2-99 (`DESIGN_TICKETS` con regla propia: sólo filas de proyecto con `DT Owner`), con dos pruebas: correcto.
- Railway, lectura con la CLI:
  - Despliegue de `3763eaa` en `SUCCESS` (2026-11-25 00:33), que incluye K2-99.
  - Los pushes de sólo docs quedaron `SKIPPED`, como manda RW-02.
  - Logs de las 11:23 a las 11:51: 600 llamadas, todas 200 (el token propio funciona), sin avisos, errores ni escrituras pendientes.
Precisión: la fila de `Design Tickets` que creó la prueba de `KMV-26-0007` no queda suelta. Su fila de la maestra existe, así que se sigue sincronizando; sólo dejan de crearse filas para trámites.
Al día: K2-102 (K2-99 y el token propio ya hechos), SPEC-B22 DP-13, `DESPLIEGUE_RAILWAY.md` RW-07 y RW-32.
Aviso para la otra máquina: `variables_railway.py --con-token` manda el token de `backend/.env` y pisaría el token propio del servidor; sin esa opción no lo toca (RW-32).

## 2026-11-25 11:56 -05:00 Consulta: borrar filas a mano sin tocar la base (K2-103)

Estado: respondido; sin cambios de código ni en Smartsheet.
Pregunta del usuario: cómo hacer si se borran filas desde Smartsheet a mano, sin borrar nada de la base.
Respuesta (revisado en `ids/recovery.py` y `childsheets/rules.py`):
- La base no se toca. El ID de la fila borrada queda registrado y no se reutiliza.
- Orden: primero la fila de la maestra (borra también los trámites que tiene debajo) y después sus filas de equipo, que ya no se recrean.
- Opcional: quitar el ID de `Linked Tracking`.
- Al revés se dispara el defecto de K2-101.
Docs: `KMV_2.0.md` K2-103; mapa MP-92b (copiado a Share).

## 2026-11-25 15:55 -05:00 Consulta: si las listas de asignación son dinámicas (K2-89)

Estado: respondido; sin cambios de código ni en Smartsheet.
Pregunta del usuario: si las listas de `DT Owner`, `Designers`, `Permitting Team` y `Records Owner` son dinámicas y sólo aparecen quienes deben.
Evidencia (sólo lectura, sin mostrar nombres ni correos): `APP_CONTACT_OPTIONS_ENABLED=false` en `backend/.env` y en Railway. Listas fijas en la maestra que aceptan cualquier contacto: 18, 12, 14 y 7. `Contact List`: 30 personas, 2 activas (`Permits`).
Respuesta: todavía no son dinámicas. Antes de encenderlo hay que completar `Contact List`; si se encendiera hoy, `Permitting Team` quedaría con 2 personas.
Docs: `KMV_2.0.md` K2-89.

## 2026-11-25 15:57 -05:00 Consulta: completar Contact List con el servicio encendido (K2-89)

Estado: respondido; sin cambios.
Respuesta: se puede. El servicio sólo lee `Contact List`, y con las listas apagadas la maestra no cambia. Hoy sólo la usa el aviso de metraje (`Footage Alerts`). Con las listas encendidas cada columna cambia al instante; por eso conviene completar todo antes de encender.
Docs: `KMV_2.0.md` K2-89.

## 2026-11-25 16:02 -05:00 Listas de asignación desde Contact List encendidas (K2-89, SPEC-B20 HP-19)

Estado: encendido y comprobado.
Pedido del usuario: encenderlas y completar `Contact List` con el servicio funcionando. Antes preguntó por qué se "perdería" gente: se aclaró que nada se borra, sólo cambia quién aparece en cada lista mientras se completa.
Hecho:
- `APP_CONTACT_OPTIONS_ENABLED=true` en Railway (`railway variable set`, sin tocar el token) y en `backend/.env`.
- Redespliegue a las 16:00, en `SUCCESS`.
Evidencia:
- Logs: migraciones sin pendientes, chequeo de salud con 200, 75 llamadas con 200, sin avisos ni errores, dos cambios de columnas en la maestra.
- Lectura a las 16:01: `Permitting Team` con 2 personas y sólo valores de su lista; `Designers` 18, `Records Owner` 14 y `DT Owner` 7, sin cambios porque su equipo no tiene activos.
La maestra sigue con 79 columnas.
Docs: `KMV_2.0.md` K2-89.

## 2026-11-25 16:45 -05:00 Revisión de un informe sobre las automatizaciones de la maestra (AU-08) y listas en uso (K2-89)

Estado: revisado y respondido; sin cambios en automatizaciones.
Pedido del usuario: revisar y responder un informe de otra sesión, que proponía corregir avisos en la maestra.
Evidencia (`get_workflows` en las seis hojas, sólo lectura):
- En la maestra sólo están encendidas las dos `Auto | Default`.
- Las versiones buenas de los avisos de Records, `Permits` y `Design Tickets` ya existen, apagadas, en sus hojas.
Respuesta (AU-08):
- Borrar, no corregir, los dos avisos viejos de la maestra.
- No agregar `Row Level = 0` en `Client | Status Update`.
- De acuerdo con los cambios de `Default Engineer` y `Default Surveyor` y con la condición que falta en `New Project (ID assigned)`.
- Probar el aviso al cliente con `OT-Others` y `KMV-26-0008`.
Listas (sólo lectura): 12 activos en `Contact List`; `Designers` 9, `Permitting Team` 7, `Records Owner` 5 y `DT Owner` 5, rehechas por el servicio.
Corrección: los correos que faltan no están en las listas de la maestra.
Docs: AUTOMATIZACIONES AU-08; `KMV_2.0.md` K2-89 (copiados a Share).

## 2026-11-25 16:51 -05:00 Revisión de Contact List y quién recibe correos durante las pruebas (K2-89)

Estado: revisado; sin cambios.
Pedido: el usuario pasó el enlace de `Contact List` (agregó y activó contactos) y aclaró que por ahora las pruebas sólo usan su contacto.
Evidencia (sólo lectura, sin correos):
- 12 activas de 30, todas con correo y equipo, sin repetidos; fila 30 vacía.
- Listas de la maestra al día (9, 7, 5 y 5).
- En Railway, el aviso de metraje está encendido: le llega a los activos de `Footage Alerts` (2, ninguno es el usuario) y a los diseñadores del proyecto. Las automatizaciones de aviso están apagadas.
Recomendado mientras se prueba: `Footage Alerts` sólo en la fila del usuario.
Docs: `KMV_2.0.md` K2-89.

## 2026-11-25 16:52 -05:00 Comprobación de los cambios en automatizaciones de la maestra (AU-08)

Estado: comprobado; sin cambios propios.
Evidencia (`get_workflows`, sólo lectura):
- `Default Engineer` y `Default Surveyor` con el disparador nuevo (al agregar o al cambiar `Type of Project`), la condición "en blanco" y encendidas.
- `DV | New Project (ID assigned)` con `Stable Tracking Project` no vacío, apagada.
- Las demás, sin cambios.
Observación: `{{Agency}}` en el asunto del correo al cliente queda vacío en las filas de proyecto; mejor en el mensaje.
Docs: AUTOMATIZACIONES AU-08 (copiado a Share).

## 2026-11-25 16:55 -05:00 Consulta: acceso de esta sesión a las automatizaciones (AU-00k)

Estado: respondido; sin cambios.
Pregunta del usuario: si esta sesión tiene acceso por Playwright o como la otra máquina.
Respuesta: sí, por el conector de Smartsheet, con las mismas herramientas para crear, cambiar, encender, apagar y borrar automatizaciones (comprobado con `search_tools`). Playwright no hace falta para esto. No se tocaron las automatizaciones porque las estaba editando la otra sesión (`update_workflow` reemplaza todo) y porque borrar no se puede deshacer.
Docs: AUTOMATIZACIONES AU-00k (copiado a Share).

## 2026-11-25 17:04 -05:00 Enlaces de vistas en todos los avisos y limpieza en la maestra (AU-09, VK-00w)

Estado: hecho, salvo un borrado que bloqueó el control de permisos.
Pedido del usuario: leer todas las automatizaciones y su "Alert someone", poner la vista que corresponde a cada una y borrar lo que ya no hace falta; después, documentar y hacer push.
Hecho:
- Herramienta de navegador instalada en este equipo (`npm install` en `herramientas/smartsheet_ui`). El usuario inició sesión a mano; `dv_list.js` (sólo lectura) dio las 9 vistas de la 2.0 con su enlace y 5 vistas de ejemplo o prueba.
- Con el conector de Smartsheet:
  - Se leyeron las 25 automatizaciones de las seis hojas.
  - Se agregaron enlaces a `AUTO | QC ALERT`, `Alert | Permit Needs Revision` y `Alert | Permit Expiring` (actualización completa, releída: referencias a columnas intactas, siguen apagadas).
  - Se borró `DV | New Task Permitting Team` de la maestra.
Bloqueado: el borrado de `DV | New Records Request` de la maestra (control de permisos de la sesión). Queda apagada.
Pendiente del usuario: borrar esa automatización y decidir sobre las 5 vistas de ejemplo o prueba.
Docs: AUTOMATIZACIONES AU-09; VISTAS VK-00w (copiados a Share).

## 2026-11-25 17:05 -05:00 Vistas de ejemplo y prueba: se quedan (VK-00w)

Estado: anotado; sin cambios en Smartsheet.
Decisión del usuario: las cinco vistas de ejemplo o prueba de la cuenta se dejan como están.
Docs: VISTAS VK-00w (copiado a Share).

## 2026-11-25 17:07 -05:00 Encendidas las automatizaciones que sólo llenan datos (AU-10)

Estado: hecho; las que mandan correo siguen apagadas, a la espera de la decisión del usuario.
Pedido del usuario: encender todas las que se puedan o deban prender, y recordar cuáles había que borrar.
Hecho (conector de Smartsheet, cada respuesta `SUCCESS` con versión nueva): 8 encendidas, que llenan fechas o estados (`QC IN`, revisiones de permisos, `LT Records`, fechas de pedido de MOT y paquetes, `Packages Completed`). En total hay 10 encendidas.
Siguen apagadas las de correo (le escribirían a personas reales; por ahora se prueba sólo con el contacto del usuario) y `Client | Status Update`.
Por borrar: `DV | New Records Request` de la maestra; `DV | New Task Permitting Team` ya se borró.
Docs: AUTOMATIZACIONES AU-10 (copiado a Share).

## 2026-11-25 17:15 -05:00 Producto ordenado: catálogos de la 2.0 en su carpeta List (K2-104)

Estado: movidas hechas; el borrado espera la confirmación del usuario.
Pedido del usuario: ordenar dentro de `Producto`, borrar lo que no se usa y quedarse prácticamente con la 2.0.
Evidencia: referencias entre hojas leídas por API (la maestra 2.0 sólo usa `Customer List`, `Project Status List` y Records 2.0). `Contact List`, `Customer List` y `Project Status List` movidas a `PROJECT KMV 2.0 - Prototype/List` (releído).
Propuesto para borrar: 1.0 (hoja, carpeta y reportes), `Project List`, `Designers List` y 6 reportes sin vista de la 2.0.
Docs: `KMV_2.0.md` K2-104; mapa MP-30 a MP-33 y diagrama; AUTOMATIZACIONES AU-00i (copiados a Share).

## 2026-11-25 17:27 -05:00 Producto limpio: sólo queda la 2.0 (K2-104)

Estado: hecho, salvo una automatización que bloqueó el control de permisos.
Pedido del usuario: borrar todos los reportes que no se necesitan y lo que no se usa; los reportes necesarios se harán después.
Evidencia:
- El reporte que queda (`KMV 2.0 | Design Projects`) sólo lee de la maestra 2.0.
- Borrados por API, cada uno comprobado dentro de `Pruebas/Producto` y con su nombre:
  - 13 reportes: 6 de la 2.0 y 7 de la 1.0.
  - 6 hojas: `PROJECT KMV`, `PROJECT KMV 1.0.0`, `Records Requests` y `Billing` de la 1.0, `Project List` y `Designers List`.
  - 3 carpetas, cada una vacía antes de borrarla.
- Árbol final releído. Logs de Railway después: 359 llamadas con 200, sin avisos ni errores.
Bloqueado otra vez: borrar `DV | New Records Request` de la maestra; la borra el usuario. La prueba `KMV-26-0007` no se tocó.
Docs: `KMV_2.0.md` K2-63 y K2-104; mapa MP-33, MP-51 y MP-52; AUTOMATIZACIONES AU-00i (copiados a Share).

## 2026-11-25 17:36 -05:00 Revisión del DASHBOARD HUB de producción y propuesta de dashboards por año para la 2.0 (K2-105)

Estado: revisado (sólo lectura) y propuesto; sin crear nada.
Pedido del usuario: revisar el dashboard y su carpeta, y hacer dashboards así por año para el prototipo, dentro de `Pruebas`.
Evidencia (API, sólo lectura, sin correos):
- `DASHBOARD HUB` (15 widgets: título y 12 imágenes con enlace).
- Carpeta `Main Dashboard` con 9 subcarpetas por tema y año.
- `Dashboard Projects 2026` y `Production KMV 2026` (números, gráficos y reporte).
- Hoja `Dashboard Metrics 2026` con `COUNTIFS` entre hojas por cliente, condado y mes.
Conector: crea dashboards con IA desde hojas, gráficos desde hojas y los agrega a un dashboard; no desde reportes.
Docs: `KMV_2.0.md` K2-105.

## 2026-11-25 17:38 -05:00 Consulta: armar los dashboards con Playwright (K2-105)

Estado: respondido; sin crear nada.
Respuesta: sí, con la herramienta del navegador ya instalada y la sesión guardada se puede hacer lo que el conector no hace. Atajo: copiar por API a `Pruebas` el `HUB` y un dashboard anual (sólo se lee producción) y después reapuntar imágenes y gráficos con Playwright.
Docs: `KMV_2.0.md` K2-105.

## 2026-11-25 17:57 -05:00 Dashboards de producción copiados y leídos; métricas 2026 de la 2.0 (K2-106, DB-xx)

Estado: datos hechos y comprobados; faltan los dashboards de la 2.0.
Pedido del usuario: copiar los dashboards, leerlos con Playwright y armar los datos de la 2.0 por cliente, pensando en 2027, sin activar avisos.
Hecho:
- Carpetas `Dashboards`, `Reference - Production copies` y `2026` en `Pruebas`.
- 13 dashboards copiados por API: producción sólo se leyó.
- Leídos con Playwright (texto y captura).
- Script `servicios/dashboards/metricas_anuales.py`: 5 hojas de métricas 2026 con fórmulas de columna y referencias entre hojas.
- Dos correcciones: `AVG(COLLECT)` en vez de `AVERAGEIFS`, y reconocer a las personas por nombre.
Evidencia (lectura por API):
- 0 celdas con error.
- `All customers`: 2 proyectos, 5 permisos y 1 MOT, igual que la maestra.
- `People`: 2 diseños y 9 permisos asignados, iguales a lo esperado.
Hallazgo: la maestra se limpió a mano a las 16:52 (quedan `KMV-26-0001` y `KMV-26-0002`); quedaron filas sueltas en las hojas de equipo.
Docs: `DASHBOARDS_KMV_2.0.md` (nuevo), `KMV_2.0.md` K2-106, índice de docs.

## 2026-11-25 18:04 -05:00 Consulta: dashboard de metraje en producción (DB-04)

Estado: respondido; sin cambios en Smartsheet.
Respuesta (API, sólo lectura): no hay uno dedicado entre los 66 dashboards visibles. El metraje está dentro de los de producción, proyectos, cliente y categoría. Ofrecido un dashboard de metraje 2.0, con desglose por tipo.
Docs: `DASHBOARDS_KMV_2.0.md` DB-04 (copiado a Share).

## 2026-11-25 18:41 -05:00 Aviso viejo de Records borrado por el usuario; diferencia entre los dos avisos de proyecto nuevo (AU-09, AU-13)

Estado: anotado.
El usuario borró `DV | New Records Request` de la maestra (la que el control de permisos no dejó borrar). Comprobado por API: ya no está.
Pregunta: diferencia entre `DV | New Project` y `DV | New Project (ID assigned)`. Respondida y anotada en AU-13.
Docs: AUTOMATIZACIONES AU-09 y AU-13 (copiado a Share).

## 2026-11-30 00:32 -05:00 Revisión de la documentación: ¿está todo listo? (pedido del usuario)

Estado: revisado; correcciones de estado hechas; quedan pendientes para producción (lista en K2-102).
Evidencia: pull de 20 commits de la otra máquina (hasta `c62ae22`); el commit local `efcee9e` se descartó porque RW-32 ya registraba la misma comprobación del token. Revisión automática de los docs: IDs repetidos, archivos citados y frases que quedaron viejas desde que el procesador corre en Railway. 164 pruebas aprobadas y 66 omitidas, ruff y formato correctos.
Correcciones:
- AUTOMATIZACIONES: el AU-10 nuevo ("encender las que se puedan") pasó a AU-88, porque AU-10 es `Auto | Default Engineer`; "por borrar" de `DV | New Records Request` cambiado a borrada (AU-09).
- `KMV_2.0.md`: estados al día al comienzo de K2-81, K2-85b, K2-89, K2-98 y K2-99; nota en K2-85f y K2-96.
- Mapa MP-61: el servicio corre en Railway, no en la PC Linux.
Sin corregir, por ser historial: frases de "reiniciar el backend" en REQUERIMIENTOS PEN-48 y PEN-49 y en la hoja 1.0, y las rutas del frontend en AGENTS, que ya avisa que esas referencias son históricas (PEN-55).

## 2026-11-30 00:38 -05:00 K2-85 explicado y dejado pendiente (decisión del usuario)

Estado: pendiente por decisión del usuario.
Consulta: qué significa "mover la fila cuando un trámite cambia de tipo". Revisado en `childsheets/rules.py` (`plan`): una fila de equipo unida a su trámite se sigue actualizando y devolviendo datos aunque el trámite ya no corresponda a esa hoja; al cambiar de `KMV-Permit` a `KMV-MOT` queda además otra fila en `MOT & Packages`, y las dos devuelven su estado a la misma fila de la maestra. Opciones propuestas: protección chica, mover la fila (HP-08) o sólo la regla de uso. El usuario lo deja pendiente.
Docs: `KMV_2.0.md` K2-85; mapa MP-92c (regla de uso: cancelar y crear otro, no cambiar el tipo).

## 2026-11-30 10:05 -05:00 Consulta: cómo funcionan los MOT y los paquetes, y cuándo se asigna a la persona de MOT (K2-107)

Estado: respondido; sin cambios.
Respuesta: no hay asignación; pedir (casilla de paquetes o trámite `KMV-MOT`) crea la fila, la fecha y el aviso a la persona fija de MOT.
Diferencia encontrada: `Alert | MOT Design Completed` le avisa a la persona de MOT y no a la coordinación, como planeaba AU-36.
Docs: `KMV_2.0.md` K2-107.

## 2026-11-30 10:07 -05:00 Aclaración: la coordinación pide MOT y el aviso a la persona de MOT es automático (K2-107)

Estado: respondido; sin cambios.
Docs: `KMV_2.0.md` K2-107.

## 2026-11-30 10:07 -05:00 Consulta: si el proyecto distingue qué tipo necesita MOT o paquetes (K2-107)

Estado: respondido; sin cambios.
Respuesta: no; lo decide la coordinación (trámite `KMV-MOT` o casilla `Prepare Packages`). Ofrecido un estudio del historial de 2026 para sugerirlo.
Docs: `KMV_2.0.md` K2-107.

## 2026-11-30 10:55 -05:00 Dato del usuario: los diseñadores los asigna la coordinación de diseño (K2-108)

Estado: propuesto; sin cambios en Smartsheet.
Dato: la coordinación de proyectos crea proyectos y pide permisos, MOT y paquetes; a los diseñadores los asigna otra coordinadora, la de diseño.
Propuesta: una vista `DESIGN COORDINATION` sobre la maestra, sólo con `Designers` editable, y un aviso apagado cuando un proyecto recibe su ID sin diseñador.
Docs: `KMV_2.0.md` K2-108.

## 2026-11-30 11:40 -05:00 Vista de coordinación de diseño y aviso de proyecto sin diseñador (K2-108)

Estado: hecho; aviso apagado y vista sin compartir, como pidió el usuario.
Pedido del usuario: avanzar con Playwright; la coordinación de proyectos sigue pudiendo asignar diseñadores; el usuario enciende después las automatizaciones.
Hecho:
- Herramienta de navegador: la sesión había vencido y el usuario volvió a entrar.
- Script nuevo `dv_raw.js` (sólo lectura) para leer la configuración de `PROJECTS`: filtro `Projects` `2065887177428868`.
- Vista `PROJECT KMV 2.0 - DESIGN COORDINATION` (`528b4eea-d54d-47a4-ad8f-330ffb27d0f9`), creada y configurada; releída y abierta: muestra sólo los proyectos.
- Aviso `DV | Project Needs Designer` en la maestra, creado apagado con el conector y releído (referencias de columna y enlace correctos).
Docs: VISTAS VK-00j2 y VK-00w; AUTOMATIZACIONES AU-17; mapa MP-48b; `KMV_2.0.md` K2-108; README de la herramienta (copiados a Share).

## 2026-12-01 11:05 -05:00 Consulta Data Shuttle (K2-109) e instrucciones nuevas para el proyecto de ChatGPT (K2-110)

Estado: hecho; sin cambios en Smartsheet.
Consulta: si Data Shuttle serviría para estos casos. Se leyó la ayuda de Smartsheet. No sirve para la maestra y las hojas de equipo (no arma madres e hijas, no copia conversaciones, no numera). Serviría para cargar Excel externos o para respaldos programados. Decisión del usuario: seguir así.
Pedido: configuración y archivos nuevos para el proyecto de ChatGPT, porque los anteriores eran del modelo relacional kmv_v4.
Hecho:
- chatgpt/INSTRUCCIONES_PROYECTO.md (5 144 caracteres) y chatgpt/00_LEEME_KMV_2.0.md (LC-xx), copiados a Share/chatgpt_kmv_2.0 con los docs de la 2.0, numerados del 00 al 10.
- Corregidas líneas viejas: mapa MP-61, MP-63, MP-73 y automatizaciones de HOJAS_Y_PIEZAS; encabezado de AUTOMATIZACIONES_2.0_RESUMEN (28 automatizaciones, 10 encendidas); nombre real quitado de VISTAS.
Docs: KMV_2.0.md K2-109 y K2-110; README del índice.

## 2026-12-01 11:45 -05:00 Revisión de las vistas que enlaza cada aviso, con la mayoría encendidos (AU-88b)

Estado: hecho, sólo lectura; un cambio pendiente de la confirmación del usuario.
Pedido del usuario: comprobar que cada aviso lleve la Dynamic View correcta, y hacerlo también con Playwright.
Hecho:
- Las 28 automatizaciones leídas con el conector: 21 encendidas.
- Con Playwright (el usuario volvió a iniciar sesión), dv_list.js y dv_dump.js: las 10 vistas existen, con su origen, su restricción por usuario y la cantidad de accesos, sin correos.
- Correctos todos los enlaces menos dos: AUTO | QC ALERT y Alert | QC overdue enlazan DESIGN, restringida por Designers, y sus destinatarios no figuran allí; les corresponde DESIGN COORDINATION.
- Advertencias: Client | Status Update está encendida y escribe a cuentas internas puestas como contacto del cliente; casi todas las vistas sólo las tiene el dueño.
Docs: AUTOMATIZACIONES AU-88b; chatgpt LC-33; mapa HOJAS_Y_PIEZAS; AUTOMATIZACIONES_2.0_RESUMEN.

## 2026-12-01 11:48 -05:00 Avisos de QC con la vista DESIGN COORDINATION; procesador revisado para la presentación (AU-88b)

Estado: hecho.
Pedido del usuario: "haz lo que debas hacer, hoy se presenta el prototipo".
Hecho:
- AUTO | QC ALERT y Alert | QC overdue: enlace cambiado de DESIGN a DESIGN COORDINATION con update_workflow. Releídos: el enlace es el nuevo, el resto igual, y siguen encendidos.
- Client | Status Update queda encendida, como la dejó el usuario.
- Procesador en Railway: consulta las seis hojas con normalidad. Último error: 16:37 UTC, "una hoja cambió durante la lectura" (el usuario encendía automatizaciones); la vuelta siguiente salió bien.
Docs: AUTOMATIZACIONES AU-88b; chatgpt LC-33.

## 2026-12-01 11:50 -05:00 Encendidas las 7 automatizaciones que faltaban (AU-88b)

Estado: hecho.
Pedido del usuario: "si faltan activar automatizaciones, actívalas".
Hecho: con el conector, enable_workflow de DV | New Package, DV | New MOT, Alert | MOT Needs QC, Alert | MOT Design Completed, Alert | Records Reminder, Alert | Ready to send invoice y Alert | Sent without payment (weekly). La de factura lista falló una vez por un corte de conexión; se comprobó que seguía apagada y se reintentó. Releídas las seis hojas: las 28 encendidas.
Docs: AUTOMATIZACIONES AU-88b; chatgpt LC-33; mapa HOJAS_Y_PIEZAS; AUTOMATIZACIONES_2.0_RESUMEN.

## 2026-12-01 11:57 -05:00 Demoras de QC y del proyecto en DESIGN COORDINATION; QC ALERT y QC IN date no son duplicados (VK-00j2, AU-88b)

Estado: hecho.
Pedido del usuario: mostrar en DESIGN COORDINATION cuánto se demora el QC y el proyecto en general; revisar si AUTO | QC ALERT y Auto | QC IN date son lo mismo y borrar uno.
Hecho:
- Con Playwright (dv_apply.js): en la tabla, Project # Days, QC IN y QC # Days; en el panel, Project # Days y QC # Days de sólo lectura. Releída: lo demás igual.
- Valores comprobados: KMV-26-0001 tiene 13 días de proyecto y 2 de QC. KMV-26-0002 muestra el texto de la fórmula porque no tiene QC IN.
- Las dos automatizaciones no son duplicadas: comparten disparador, pero una avisa y la otra pone la fecha. No se borró ninguna.
Docs: VISTAS VK-00j2; AUTOMATIZACIONES AU-88b.

## 2026-12-01 12:01 -05:00 QC # Days vacía cuando no hay QC IN (VK-00j2)

Estado: hecho.
Pedido del usuario: "dale", para cambiar el texto que mostraba QC # Days sin fecha de QC.
Hecho: fórmula de columna de la maestra cambiada por API (comprobado antes que la hoja está en Pruebas). El texto final "Add date QC IN" pasó a vacío; el resto de la fórmula, igual. Releída: título y bloqueo iguales, 79 columnas. Valores: KMV-26-0001 sigue en 2 días; KMV-26-0002 y los trámites, vacíos.
Docs: VISTAS VK-00j2.

## 2026-12-01 12:41 -05:00 Integrados los commits de la otra máquina; AU-10b renumerado a AU-88b

Estado: hecho; falta el push del usuario.
Contexto: el push del usuario fue rechazado porque GitHub tenía dos commits de la otra máquina (fac1da9 y 82f8209, sólo docs).
Hecho:
- Rebase de los 6 commits locales sobre origin/main.
- Conflictos resueltos:
  - MP-61: queda el texto de la otra máquina, que dice lo mismo.
  - AUTOMATIZACIONES: se conservan las dos partes ("DV | New Records Request" borrada, de la otra máquina, y el registro del 2026-12-01).
  - Bitácora: en orden de fecha.
- El registro del 2026-12-01 pasa de AU-10b a AU-88b, porque la otra máquina renumeró AU-10 (el del 2026-11-25) a AU-88.
- LEEME de ChatGPT: regla MP-92c (tipo equivocado: cancelar y crear otro).
Docs: AUTOMATIZACIONES AU-88b; chatgpt LC-27 y LC-33; copias de Share al día.

## 2026-12-02 00:44 -05:00 Revisión de lo nuevo de la otra máquina (7 commits, hasta 49dbd86)

Estado: revisado; resumen de automatizaciones puesto al día.
Evidencia: pull sin conflictos. Sin IDs repetidos en los docs; los archivos nuevos de `chatgpt/` no tienen correos ni tokens. Por API, sólo lectura: los 18 avisos por correo de las seis hojas encendidos, cada uno con el enlace a la vista de quien lo recibe (los de QC a `DESIGN COORDINATION`); con las 10 que sólo llenan datos, 28 encendidas.
Corregido:
- `AUTOMATIZACIONES_2.0_RESUMEN.md`: el cuerpo seguía en el estado del 2026-11-22 (29, todas apagadas, ideas, viejas por borrar). Puesto al día: 28 encendidas, `AUTO | QC ALERT` a dos personas, enlaces de QC, `Client | Status Update` encendida, viejas borradas, AR-19 nuevo (`DV | Project Needs Designer`) y sección "Antes de usarlas con gente real" (AR-90 a AR-93).
- AUTOMATIZACIONES AU-17: encendida el 2026-12-01.
Para el usuario: vistas sin compartir, así que los avisos llevan enlaces que quien los recibe no puede abrir; avisos de filas de prueba que les llegan a personas reales; AR-04 (sólo avisos de asignación en MOT) frente a AU-34 y AU-36 encendidas; a quién va AU-36.

## 2026-12-09 12:15 -05:00 Consumo de API sin uso del prototipo: 381 556 llamadas en 30 días (K2-111)

Estado: analizado; propuesta pendiente de la decisión del usuario.
Pedido del usuario: revisar Share/Info: CSV y captura de Admin Center > API, sin trabajo en el prototipo en 8 días.
Evidencia (sólo lectura):
- CSV: 360 635 llamadas del procesador a las hojas del prototipo, todas GET; sin escrituras desde el 2026-12-02.
- Registro de Railway (16:51 a 17:14 UTC): unas 22 llamadas por minuto en reposo. El ciclo completo corre cada 60 s aunque nada cambie, y el ID Manager relee la maestra cada vez (monitor.py, _wait).
Docs: KMV_2.0.md K2-111.

## 2026-12-09 12:57 -05:00 Menos llamadas en reposo: ID Manager con versión, Obs liviano y horario de descanso (K2-111, SPEC-B21 CA-06 a CA-08)

Estado: hecho en código y probado; falta el push del usuario y medir en Railway.
Pedido del usuario: "dale", después de la propuesta de K2-111. Preguntas: si interrumpe algo (no: Railway cambia de versión con el bloqueo de DP-05) y si en horario de trabajo va igual de rápido (sí).
Consulta previa: si la API se cobra aparte. No: viene con el plan Business o Enterprise y sólo tiene un límite de 300 por minuto por token. Fuentes oficiales:
- help.smartsheet.com/articles/1072100-smartsheet-api-faqs
- developers.smartsheet.com/api/smartsheet/introduction
- developers.smartsheet.com/api/smartsheet/guides/advanced-topics/scalability-options
- help.smartsheet.com/articles/2483686-view-api-users-and-usage-data
Ninguna menciona cobro por llamada.
Hecho:
- monitor.py: el ID Manager se salta con la misma versión de la maestra; corre si la pasada anterior escribió o falló, sin versión, o cada IDS_MONITOR_FORCE_SECONDS (600). Las versiones entre ciclos se comparten con los pasos (VersionBoard).
- quiet.py (nuevo): horario de descanso (20-7 y domingos, America/Lima). Sin cambios recientes, consulta cada 120 s y ciclo cada 300 s; con un cambio, ritmo normal.
- obs/sync.py: lee primero sólo las conversaciones; workspace, columnas y filas sólo si hay un comentario nuevo. Los de filas borradas quedan en memoria y no se releen.
- config.py, main.py y .env.example: variables nuevas con valores por defecto, sin cambios en Railway.
Evidencia: pytest 238 pasan (8 nuevas en test_ids_monitor, test_quiet_hours y test_obs_sync); ruff check y ruff format --check sin errores.
Docs: SPEC-B21 (CA-06 a CA-08, CA-B21-08 a 10); KMV_2.0 K2-111; mapa MP-72 a MP-74; DESPLIEGUE RW-13b y RW-16; LEEME de ChatGPT LC-32.

## 2026-12-15 23:57 -05:00 Revisión en vivo de las Dynamic Views (VK-00w2)

Estado: hecho, sólo lectura; nada cambiado en Smartsheet.
Pedido del usuario: revisar en vivo las Dynamic Views con Playwright; autorizó instalar lo necesario.
Hecho:
- `herramientas/smartsheet_ui` instalada en el equipo Windows (`npm ci`; Chromium de Playwright ya estaba). El usuario inició sesión a mano.
- Leídas las 10 vistas con `dv_list.js` y `dv_dump.js`. Filtros de hoja y textos de ayuda del panel releídos en la pantalla de ajustes, sin guardar.
Evidencia y diferencias con la guía:
- Ya no aparecen las 5 vistas de ejemplo o de prueba.
- Columnas de más en la tabla de `PROJECTS` (`Priority`, `Construction Manager`, `Contractor`), de `PERMITS` (`Priority`, `Customer`, otro orden) y de `MOT & PACKAGES` (`Agency`).
- El texto de ayuda del panel está apagado en `PROJECTS` y `PERMITS`.
- Ahora están compartidas `DESIGN` (grupo `DV Designers`) y `PERMITS TEAM` (grupo `DV Permit Team`), y `MOT & PACKAGES` tiene 3 personas además del dueño.
- Lo demás coincide con la guía.
Docs: VISTAS VK-00w y VK-00w2; AUTOMATIZACIONES_2.0_RESUMEN AR-90; README de `herramientas/smartsheet_ui` (instalación en Windows).
Actualización (2026-12-16): el usuario confirmó que las columnas y los accesos nuevos los puso él; las columnas pasaron a VISTAS VK-12, VK-17 y VK-32.
Pendiente del usuario: los textos de ayuda del panel; compartir las vistas que siguen sólo con el dueño.

## 2026-12-16 00:07 -05:00 Foto y respaldo de las 10 vistas de la 2.0 (VA-80 a VA-92)

Estado: hecho, sólo lectura; nada borrado ni cambiado.
Pedido del usuario: documentar cómo está todo antes de borrar casi todas las vistas (dejaría probablemente las de diseño y de permisos) y darle opciones.
Hecho: con `herramientas/smartsheet_ui` se leyeron `config`, `form` y accesos de las 10 vistas. El respaldo exacto está en `vistas_anteriores/respaldo_2026-12-16.json`, sin correos (comprobado: ningún `@`). La descripción legible está en `vistas_anteriores/kmv_2_0_estado_2026-12-16.md`, con los avisos que enlazan cada vista según AUTOMATIZACIONES (2026-12-01).
Pendiente del usuario: qué vistas se quedan y si se borran o se archivan. Antes de borrar: volver a buscar en vivo qué automatizaciones y dashboards enlazan cada vista (PW-16) y decidir qué pasa con esos avisos.

## 2026-12-16 00:33 -05:00 Borradas 8 vistas de la 2.0; quedan DESIGN y PERMITS TEAM (K2-112)

Estado: hecho; los avisos con enlace roto esperan decisión del usuario.
Pedido del usuario: "borraremos todas excepto las 2" (las de diseño y permisos) y "recuerda documentar o tener un documento que recuerde todas las DV como estaban configuradas a detalle".
Antes de borrar:
- Configuración de las 10 vistas documentada y respaldada (entrada anterior, VA-80 a VA-92).
- Enlaces buscados por API, sólo lectura, con un script temporal fuera del repo que no imprime el token: reglas de automatización de las 35 hojas de Pruebas y los 66 dashboards visibles. Ningún dashboard las enlaza; 18 avisos encendidos llevan enlace a una vista.
Hecho: borradas con `Delete View`, comprobando el nombre en pantalla antes de cada una: `PROJECTS`, `PERMITS`, `DESIGN COORDINATION`, `MOT & PACKAGES`, `RECORDS`, `BILLING`, `DESIGN TICKETS` y `CUSTOMERS`.
Evidencia: lista releída con `dv_list.js`: quedan sólo `PROJECT KMV 2.0 - DESIGN` (grupo `DV Designers`) y `PROJECT KMV 2.0 - PERMITS TEAM` (grupo `DV Permit Team`). Hojas, automatizaciones y servicio sin cambios; maestra con 79 columnas.
Efectos: 14 avisos encendidos quedaron con el enlace a una vista borrada (AU-88c). Perdieron el acceso 3 personas de `MOT & PACKAGES`, y 1 persona y el grupo `DV Permit Team` en `RECORDS` y `CUSTOMERS`.
Docs: VISTAS VK-00w3 y nota de estado; `vistas_anteriores` README VA-08d y estado VA-80 a VA-89; AUTOMATIZACIONES AU-88c; RESUMEN AR-90; KMV_2.0 K2-112; mapa HOJAS_Y_PIEZAS; chatgpt LC-15 y LC-34; PLAYWRIGHT PW-35. Las copias de `Share` no están en este equipo: hay que ponerlas al día desde el equipo Linux.
Pendiente del usuario: qué hacer con los 14 avisos y por dónde trabajan ahora la coordinación y los equipos que perdieron su vista.
Decisión del usuario (2026-12-16): los 14 avisos se dejan como están por ahora, mientras esté documentado (AU-88c, K2-112).

## 2026-12-18 01:23 -05:00 Integrados los commits de la otra máquina (1a57c7d y 13b5a18); el borrado de vistas pasa a K2-112

Estado: hecho; falta el push del usuario.
Contexto: el usuario hizo pull con 6 commits locales sin subir (e748f04 del 2026-12-02 y los cinco del 2026-12-15 y 16). La otra máquina había subido dos del 2026-12-09 (consumo de API en reposo y horario de descanso, K2-111). El merge quedó con conflictos en `KMV_2.0.md` y en la bitácora.
Hecho:
- `KMV_2.0.md`: queda K2-111 de la otra máquina (2026-12-09). El borrado de vistas, que también se había numerado K2-111, pasa a K2-112.
- Bitácora: entradas en orden de fecha; en las del borrado de vistas, K2-111 pasa a K2-112.
- Referencias al borrado de vistas renumeradas: AUTOMATIZACIONES AU-88c, chatgpt LC-15 y mapa HOJAS_Y_PIEZAS. Las demás K2-111 (DESPLIEGUE, SPEC-B21, LC-32) son de la otra máquina y siguen igual.
- El resto se combinó solo, incluido el código de la otra máquina, sin cambios de este lado.
Evidencia: en el equipo Windows, pytest da 170 pasan y 68 omitidas (piden PostgreSQL 18 local); ruff check y ruff format --check sin errores. Railway no redespliega con este push, porque de este lado sólo cambian docs (DESPLIEGUE, ajustes del servicio).

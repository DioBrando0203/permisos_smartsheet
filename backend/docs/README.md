# Documentación del backend

Estado 2026-11-16 (PEN-55): este backend conserva el procesador y catálogo. El panel de permisos y GIS están en el proyecto vecino `../gis_permisos`, relativo a la raíz del repositorio; sus specs y rutas históricas en esta documentación son referencia anterior al traslado. No se ejecutaron pruebas tras el retiro por pedido del usuario.

Fuente de verdad del servicio que lee y modifica permisos de hojas de Smartsheet. Metodología: desarrollo guiado por especificaciones (SDD), igual que el frontend. Ningún cambio de comportamiento entra sin spec; ninguna spec queda sin prueba.

## Orden de lectura para una IA o persona nueva

1. `GUIA_IA.md`: protocolo, definición de terminado y prohibiciones. Obligatorio.
2. `ARQUITECTURA.md`: capas, paquetes, dependencias permitidas, flujos y contrato.
3. La spec afectada en `specs/`.
4. `reglas_programacion/REGLAS.md` (PY-xx, SM-xx) y `patrones/PATRONES.md` antes de escribir código.
5. `bloqueos/BLOQUEOS.md` antes de diagnosticar un fallo.

## Mapa

- `GUIA_IA.md`: protocolo para agentes IA.
- `ARQUITECTURA.md`: estructura y límites entre módulos.
- `REQUERIMIENTOS.md`: requisitos verificables (RQ-xx), límites honestos y backlog priorizado (PEN-xx) con su estado.
- `KMV_2.0.md`: estado actual de la versión vigente 2.0 (hojas, IDs, qué hace cada quien, qué hace el servicio, columnas, reportes, configuración, pendientes y opinión) (K2-xx). Leer primero.
- `mapa_2.0/`: la 2.0 de un vistazo para personas: hojas, vistas, reportes, automatizaciones, qué hace el servicio, flujo de un proyecto y diagramas (MP-xx).
- `VISTAS_KMV_2.0.md`: cómo armar cada Dynamic View de la 2.0 (VK-xx).
- `AUTOMATIZACIONES_KMV_2.0.md`: automatizaciones de cada hoja de la 2.0 (AU-xx).
- `AUTOMATIZACIONES_2.0_RESUMEN.md`: lista de las automatizaciones que existen en la 2.0, para qué sirve cada una, cuáles son ideas y a quién avisan (AR-xx).
- `DASHBOARDS_KMV_2.0.md`: dashboards por año de la 2.0: referencia de producción, hojas de métricas, año siguiente y pendientes (DB-xx).
- `chatgpt/`: instrucciones y contexto vigente (LC-xx) para el proyecto de ChatGPT del usuario; se copian a `Share` con los docs de la 2.0 (`KMV_2.0.md` K2-110). Actualizar `00_LEEME_KMV_2.0.md` cuando cambie el estado.
- `DESPLIEGUE_RAILWAY.md`: estado del procesador en Railway, cambios del día a día, cómo leer los logs, pruebas en vivo y preguntas del usuario (RW-xx).
- `vistas_anteriores/`: Dynamic Views de prueba anteriores a la 2.0, qué tenía cada una y cómo funcionaba, documentadas antes de borrarlas (VA-xx).
- `PLAYWRIGHT_SMARTSHEET.md`: cómo revisar y configurar con navegador lo que la API no permite (Dynamic Views, formato condicional, Admin Center), sólo con autorización del usuario (PW-xx); herramienta en `herramientas/smartsheet_ui/`.
- `HOJA_PROJECT_KMV.md`: la hoja PROJECT KMV 1.0.0 (versión anterior) y sus catálogos, columnas, fórmulas, automatizaciones, vistas, reportes y lo que el servicio hace sobre ella (HK-xx).
- `ANALISIS_COLUMNAS_KMV.md`: uso medido de cada columna en las hojas originales 2025 y 2026, capacidad de la maestra anual, columnas a quitar y hojas hijas (AC-xx, PEN-45).
- `specs/SPEC-B01-hojas.md`: listado y detalle de hojas.
- `specs/SPEC-B02-permisos.md`: CRUD de permisos de una hoja.
- `specs/SPEC-B03-usuarios.md`: personas con acceso y sus hojas (vista por usuario).
- `specs/SPEC-B04-cliente-smartsheet.md`: cliente HTTP, reintentos, paginación, errores y caché.
- `specs/SPEC-B05-auditoria.md`: auditoría de una hoja, comparación de hojas y resumen de acceso.
- `specs/SPEC-B06-operaciones-masivas.md`: copiar permisos y quitar accesos en bloque, con simulación.
- `specs/SPEC-B07-revision-cuenta.md`: revisión de riesgos de toda la cuenta.
- `specs/SPEC-B08-actividad.md`: actividad de una hoja e historial de filas, directo de Smartsheet.
- `specs/SPEC-B09-calidad-datos.md`: repetidos, vacíos y formato en columnas de una hoja.
- `specs/SPEC-B10-automatizaciones.md`: salud de las alertas y flujos de Smartsheet.
- `specs/SPEC-B12-carga-disenadores.md`: trabajo abierto de cada diseñador por fase y si tiene acceso a sus hojas.
- `specs/SPEC-B14-mapa.md`: vía, milepost, jurisdicción y parcela de un punto o tramo, desde servicios GIS públicos (borrador, PEN-29).
- `specs/SPEC-B15-asociaciones.md`: validación de asociaciones entre proyecto y cliente contra un catálogo configurable, sólo lectura (PEN-24).
- `specs/SPEC-B19-hoja-hija-facturacion.md`: hoja hija de Facturación con el contexto y las cantidades de la maestra y `Invoice Status` de vuelta (PEN-49).
- `specs/SPEC-B21-registro-y-consumo.md`: registro de eventos (`GET /api/ids/logs`) y consumo de API del servicio: lectura en un pedido, freno, pasos que se saltan sin cambios y consulta lenta de noche.
- `specs/SPEC-B22-despliegue-servidor.md`: el procesador en un servidor (Railway u otro): imagen Docker, migraciones automáticas, base por URL, un solo procesador, mudanza verificada de la base y alternativas evaluadas (DP-xx).
- `specs/SPEC-B18-hoja-hija-records.md`: hoja hija de Records creada y mantenida por el procesador desde la casilla `Records Needed` (PEN-49).
- `specs/SPEC-B17-obs-conversaciones.md`: conversaciones de cada fila copiadas a la columna Obs por el procesador (PEN-46).
- `specs/SPEC-B16-catalogo-linked-tracking.md`: capacidades nativas verificadas, catálogo de proyectos, validación de Linked Tracking y sincronización de la hoja catálogo (PEN-24).
- `../../servicios/ids/SPEC.md`: servicio de IDs, simulación, seguridad y límites de escritura (PEN-24).
- `specs/SPEC-B11-referencias.md`: valores que no existen en una hoja catálogo (por ejemplo, diseñadores).
- `decisiones/ADR.md`: decisiones con contexto y consecuencias.
- `reglas_programacion/REGLAS.md`: código limpio (PY-xx) y reglas de Smartsheet (SM-xx).
- `patrones/PATRONES.md`: patrones de diseño en uso, cuándo aplicarlos y antipatrones.
- `reglas_estilos/REGLAS.md`: nombres, formato, docstrings y mensajes.
- `reglas_calidad/REGLAS.md`: pruebas y revisión.
- `estilos/API.md`: convenciones del contrato HTTP, endpoints y códigos de error.
- `tecnologias/STACK.md`: dependencias y fuentes primarias.
- `calidad/PLAN_CALIDAD.md`: qué prueba cada archivo de tests.
- `calidad/RESULTADOS.md`: última ejecución verificada.
- `bloqueos/BLOQUEOS.md`: problemas conocidos.
- `bitacora/BITACORA.md`: registro de trabajo.

## Formato

Escritos para IA con bajo costo de tokens: listas, `clave: valor`, IDs citables. Sin tablas, separadores ni relleno. Plantilla de spec compartida: `frontend/docs/specs/PLANTILLA.md`.

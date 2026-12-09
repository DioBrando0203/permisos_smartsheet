"""Procesador periódico opcional: simula por defecto; asigna sólo con coordinador autorizado."""

import asyncio
import logging
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from datetime import UTC, datetime

import psycopg

from app.core.errors import AppError
from app.services.ids import pilot
from app.services.ids.cli import DSN
from app.services.ids.connector import IdConnector
from app.services.ids.preview import build_dry_run_report
from app.services.ids.processor import process_report
from app.services.ids.quiet import QuietHours
from app.services.smartsheet import SmartsheetClient
from app.services.step_gate import VersionBoard

logger = logging.getLogger(__name__)
_LOCK = 714382002
# Resultados con escritura: pueden habilitar hijas, así que el siguiente ciclo va enseguida.
_WROTE = frozenset(
    {"confirmed", "registered", "inherited", "rescoped", "detached", "followed", "adopted"}
)


@dataclass(frozen=True)
class IdlePolling:
    """Consulta lenta tras `after` segundos sin cambios (SPEC-B21 CA-05)."""

    after: float
    poll_seconds: float


class IdMonitor:
    def __init__(
        self,
        client: SmartsheetClient,
        enabled: bool,
        interval: int,
        *,
        connector_factory: Callable[[], IdConnector] | None = None,
        max_rows: int = 5,
        dsn: str = DSN,
        after_cycle: Callable[[], Awaitable[dict]] | None = None,
        poll_seconds: float | None = None,
        obs_sync: Callable[[], Awaitable[dict]] | None = None,
        customer_change: bool = False,
        child_syncs: dict[str, Callable[[], Awaitable[dict]]] | None = None,
        idle: IdlePolling | None = None,
        retry_seconds: float = 30.0,
        clock: Callable[[], float] = time.monotonic,
        board: VersionBoard | None = None,
        force_seconds: float = 600.0,
        quiet: QuietHours | None = None,
    ) -> None:
        self.client = client
        self.enabled = enabled
        self.interval = max(10, interval)
        self.connector_factory = connector_factory
        self.max_rows = max(1, max_rows)
        self.dsn = dsn
        # Paso opcional tras asignar (sincronizar el catálogo); sus fallos no afectan a los IDs.
        self.after_cycle = after_cycle
        # Entre ciclos se consulta la versión de la hoja; un cambio adelanta el ciclo (ID-43).
        self.poll_seconds = poll_seconds
        self.last_catalog: dict | None = None
        # Copia de conversaciones a Obs (SPEC-B17); aislada como el catálogo.
        self.obs_sync = obs_sync
        # Cambio de cliente y hijas al día (SPEC-ID01 ID-44 a ID-47); apagado por defecto.
        self.customer_change = customer_change
        self.last_obs: dict | None = None
        # Hojas hijas (SPEC-B18, SPEC-B19); cada una aislada como Obs.
        self.child_syncs = dict(child_syncs or {})
        self.last_children: dict[str, dict] = {}
        self.idle = idle
        # Espera entre intentos de tomar el bloqueo o de reconectar con PostgreSQL (DP-05).
        self.retry_seconds = max(0.0, retry_seconds)
        self.clock = clock
        # Con versiones compartidas, el ID Manager se salta si la maestra no cambió (CA-06).
        self.board = board
        self.force_seconds = max(0.0, force_seconds)
        self._id_versions: tuple[int, ...] | None = None
        self._id_ran_at: float | None = None
        # Esperas más largas de noche y los domingos, sólo sin cambios recientes (CA-08).
        self.quiet = quiet
        self._changed_at = clock()
        self.active = False
        self.last_run: str | None = None
        self.last_error: str | None = None
        self.last_counts: dict[str, int] = {}
        self.last_outcomes: dict[str, int] = {}
        self.last_results: list[dict] = []
        self.task: asyncio.Task | None = None

    @property
    def mode(self) -> str:
        """`assign` sólo si se construyó con todas las barreras de escritura activas."""
        return "assign" if self.connector_factory is not None else "simulation"

    def start(self) -> None:
        if self.enabled and (self.task is None or self.task.done()):
            self.task = asyncio.create_task(self._run())

    async def stop(self) -> None:
        if self.task:
            self.task.cancel()
            await asyncio.gather(self.task, return_exceptions=True)

    async def run_cycle(self) -> dict:
        """Un ciclo: DRY_RUN y, en modo asignación, procesamiento secuencial acotado."""
        counts, outcomes, results = await self._id_pass()
        if self.connector_factory is not None:
            if self.after_cycle is not None:
                try:
                    self.last_catalog = await self.after_cycle()
                except Exception:
                    logger.exception("ciclo: falló el paso catalog")
                    self.last_catalog = {"error": "catalog_sync_failed"}
            if self.obs_sync is not None:
                try:
                    self.last_obs = await self.obs_sync()
                except Exception as error:
                    logger.exception("ciclo: falló el paso obs")
                    self.last_obs = {"error": "obs_sync_failed", "type": type(error).__name__}
            for name, step in self.child_syncs.items():
                try:
                    self.last_children[name] = await step()
                except Exception as error:
                    logger.exception("ciclo: falló el paso %s", name)
                    failed = {"error": f"{name}_failed", "type": type(error).__name__}
                    self.last_children[name] = failed
        self.last_counts = counts
        self.last_outcomes = outcomes
        self.last_results = results
        self.last_error = None
        self.last_run = datetime.now(UTC).isoformat()
        return {"mode": self.mode, "counts": counts, "outcomes": outcomes, "results": results}

    async def _id_pass(self) -> tuple[dict, dict[str, int], list[dict]]:
        """DRY_RUN y asignación; sin cambios en la maestra repite el último conteo (CA-06).

        Las versiones se leen antes de correr: si el pase escribió, el siguiente ve la versión
        nueva y vuelve a mirar una vez. Un error deja el registro vacío y obliga a correr.
        """
        versions = await self.board.of(self._sheets()) if self.board else None
        if self._id_fresh(versions):
            return self.last_counts, {}, []
        self._id_versions = None
        report = await build_dry_run_report(
            self.client, self.dsn, customer_change=self.customer_change
        )
        results: list[dict] = []
        outcomes: dict[str, int] = {}
        if self.connector_factory is not None:
            outcomes = await process_report(
                self.connector_factory(), report, limit=self.max_rows, results=results
            )
        if not _WROTE & outcomes.keys():
            self._id_versions, self._id_ran_at = versions, self.clock()
        return report["counts"], outcomes, results

    def _id_fresh(self, versions: tuple[int, ...] | None) -> bool:
        """Misma versión que el último pase limpio y dentro del forzado."""
        if versions is None or versions != self._id_versions or self._id_ran_at is None:
            return False
        return self.clock() - self._id_ran_at < self.force_seconds

    @staticmethod
    def _sheets() -> tuple[str, ...]:
        return tuple(item[0] for item in pilot.SHEETS)

    async def run_once(self) -> dict:
        """Ciclo a demanda con el mismo bloqueo global: nunca se solapa con el periódico."""
        conn = await asyncio.to_thread(
            psycopg.connect, self.dsn, connect_timeout=5, autocommit=True
        )
        try:
            lock = await asyncio.to_thread(
                conn.execute, "SELECT pg_try_advisory_lock(%s)", (_LOCK,)
            )
            if not lock.fetchone()[0]:
                raise AppError("IDS_PROCESSOR_BUSY", "El procesador de IDs está en ejecución.", 409)
            return await self.run_cycle()
        finally:
            await asyncio.to_thread(conn.close)

    async def _wait(self, *, quick: bool) -> None:
        """Hasta `interval` segundos; un cambio en la hoja o una escritura acortan la espera."""
        if not self.poll_seconds:
            await asyncio.sleep(self._interval())
            return
        if quick:
            self._changed_at = self.clock()
            await asyncio.sleep(self.poll_seconds)
            return
        baseline = await self._versions()
        waited, limit = 0.0, self._interval()
        while waited < limit:
            step = self._poll_step()
            await asyncio.sleep(step)
            waited += step
            current = await self._versions()
            if baseline is None:
                baseline = current
            elif current is not None and current != baseline:
                self._changed_at = self.clock()
                return

    def _poll_step(self) -> float:
        """Rápida mientras hay cambios; lenta tras `idle.after` segundos quietos (CA-05, CA-08)."""
        fast = self.poll_seconds or 1.0
        if self.idle is None or not self._idle():
            return fast
        slow = self.idle.poll_seconds
        if self.quiet is not None and self.quiet.active():
            slow = max(slow, self.quiet.poll_seconds)
        return max(fast, slow)

    def _interval(self) -> float:
        """Ciclo completo: cada `interval`; en el horario de descanso y sin cambios, más largo."""
        if self.quiet is None or not self._idle() or not self.quiet.active():
            return self.interval
        return max(self.interval, self.quiet.interval_seconds)

    def _idle(self) -> bool:
        """Sin cambios desde hace `idle.after`; con el primer cambio vuelve el ritmo normal."""
        return self.idle is not None and self.clock() - self._changed_at >= self.idle.after

    async def _versions(self) -> tuple[int, ...] | None:
        """Versión de cada hoja configurada; None si Smartsheet no responde (se espera más).

        Con versiones compartidas, la última consulta antes del ciclo sirve también al ciclo.
        """
        if self.board is not None:
            return await self.board.of(self._sheets())
        try:
            return tuple([await self.client.sheet_version(item[0]) for item in pilot.SHEETS])
        except AppError:
            return None

    async def _run(self) -> None:
        """Procesa mientras tenga el bloqueo global; si no lo consigue, reintenta (SPEC-B22 DP-05).

        Otra instancia con el bloqueo (en un despliegue, la versión nueva arranca antes de que se
        apague la anterior) o PostgreSQL caído no detienen el procesador para siempre: espera
        `retry_seconds` y vuelve a intentar. Nunca procesan dos a la vez.
        """
        while True:
            await self._hold()
            await asyncio.sleep(self.retry_seconds)

    async def _hold(self) -> None:
        conn = None
        try:
            conn = await asyncio.to_thread(
                psycopg.connect, self.dsn, connect_timeout=5, autocommit=True
            )
            lock = await asyncio.to_thread(
                conn.execute, "SELECT pg_try_advisory_lock(%s)", (_LOCK,)
            )
            if not lock.fetchone()[0]:
                if self.last_error != "processor_already_active":
                    logger.info("procesador en espera: otra instancia tiene el bloqueo")
                self.last_error = "processor_already_active"
                return
            self.active = True
            self.last_error = None
            while True:
                try:
                    await asyncio.to_thread(conn.execute, "SELECT 1")
                    await self.run_cycle()
                except psycopg.Error:
                    raise
                except Exception:
                    logger.exception("ciclo: falló el procesador (%s)", self.mode)
                    self.last_error = f"{self.mode}_failed"
                    self.last_run = datetime.now(UTC).isoformat()
                await self._wait(quick=bool(_WROTE & self.last_outcomes.keys()))
        except psycopg.Error:
            logger.error("procesador en pausa: sin conexión a PostgreSQL; se reintenta")
            self.last_error = "database_unavailable"
        finally:
            self.active = False
            if conn:
                await asyncio.to_thread(conn.close)

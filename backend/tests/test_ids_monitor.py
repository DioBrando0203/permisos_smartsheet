"""Monitor del procesador: fallos en el registro y consulta lenta sin cambios (SPEC-B21).

CA-B21-03, CA-B21-07 y CA-B21-08; sin red ni PostgreSQL.
"""

import logging
from unittest.mock import AsyncMock, Mock

import pytest

import app.services.ids.monitor as module
from app.core.errors import AppError
from app.services.step_gate import VersionBoard

EMPTY = {"counts": {}, "pending_or_conflicting_rows": []}


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


async def test_failed_step_is_logged(monkeypatch, caplog) -> None:
    monkeypatch.setattr(module, "build_dry_run_report", AsyncMock(return_value=EMPTY))
    monkeypatch.setattr(module, "process_report", AsyncMock(return_value={}))

    async def broken() -> dict:
        raise ValueError("falla sintética")

    monitor = module.IdMonitor(
        AsyncMock(), True, 60, connector_factory=Mock(), child_syncs={"records": broken}
    )
    caplog.set_level(logging.ERROR)
    await monitor.run_cycle()
    assert monitor.last_children["records"] == {"error": "records_failed", "type": "ValueError"}
    assert "ciclo: falló el paso records" in caplog.text
    assert "ValueError: falla sintética" in caplog.text


async def test_monitor_polls_slower_when_idle(monkeypatch) -> None:
    clock, slept = Clock(), []

    async def fake_sleep(seconds: float) -> None:
        slept.append(seconds)
        clock.now += seconds

    monkeypatch.setattr(module.asyncio, "sleep", fake_sleep)
    client = AsyncMock()
    client.sheet_version.return_value = 7
    idle = module.IdlePolling(after=120, poll_seconds=30)
    monitor = module.IdMonitor(client, True, 60, poll_seconds=5, idle=idle, clock=clock)
    await monitor._wait(quick=False)
    await monitor._wait(quick=False)
    assert slept == [5] * 24  # los primeros 120 s sin cambios, consulta rápida
    slept.clear()
    await monitor._wait(quick=False)
    assert slept == [30, 30]  # quieta: consulta lenta
    versions = iter([7, 7, 8])
    client.sheet_version.side_effect = lambda _sheet: next(versions)
    slept.clear()
    await monitor._wait(quick=False)  # cambia en la segunda consulta y vuelve a la rápida
    assert slept == [30, 30] and monitor._poll_step() == 5


async def test_id_pass_skips_when_master_unchanged(monkeypatch) -> None:
    build = AsyncMock(return_value={"counts": {"rows": 3}, "pending_or_conflicting_rows": []})
    process = AsyncMock(return_value={})
    monkeypatch.setattr(module, "build_dry_run_report", build)
    monkeypatch.setattr(module, "process_report", process)
    clock, client = Clock(), AsyncMock()
    client.sheet_version.return_value = 7
    board = VersionBoard(client, max_age=0, clock=clock)
    monitor = module.IdMonitor(
        client, True, 60, connector_factory=Mock(), board=board, force_seconds=600, clock=clock
    )
    await monitor.run_cycle()
    await monitor.run_cycle()
    assert build.await_count == 1 and monitor.last_counts == {"rows": 3}  # misma versión
    client.sheet_version.return_value = 8
    await monitor.run_cycle()
    assert build.await_count == 2  # la maestra cambió
    process.return_value = {"confirmed": 1}
    await monitor.run_cycle()  # misma versión, pero el pase anterior no escribió: se salta
    assert build.await_count == 2
    client.sheet_version.return_value = 9
    await monitor.run_cycle()  # cambió y escribe
    process.return_value = {}
    await monitor.run_cycle()  # el pase anterior escribió: corre aunque la versión sea igual
    await monitor.run_cycle()  # pase limpio con versión 9: ahora sí se salta
    assert build.await_count == 4
    clock.now += 601
    await monitor.run_cycle()
    assert build.await_count == 5  # forzado
    client.sheet_version.return_value = 10
    build.side_effect = ValueError("falla sintética")
    with pytest.raises(ValueError):
        await monitor.run_cycle()
    build.side_effect = None
    await monitor.run_cycle()
    assert build.await_count == 7  # tras un error corre aunque nada haya cambiado
    client.sheet_version.side_effect = AppError("SMARTSHEET_ERROR", "sin versión", 502)
    await monitor.run_cycle()
    assert build.await_count == 8  # sin versión fiable, corre


async def test_id_pass_always_runs_without_shared_versions(monkeypatch) -> None:
    build = AsyncMock(return_value=EMPTY)
    monkeypatch.setattr(module, "build_dry_run_report", build)
    monkeypatch.setattr(module, "process_report", AsyncMock(return_value={}))
    monitor = module.IdMonitor(AsyncMock(), True, 60, connector_factory=Mock())
    await monitor.run_cycle()
    await monitor.run_cycle()
    assert build.await_count == 2

"""Horario de descanso del monitor (SPEC-B21 CA-08, CA-B21-10); sin red ni PostgreSQL."""

from datetime import datetime
from unittest.mock import AsyncMock
from zoneinfo import ZoneInfo

import pytest

import app.services.ids.monitor as module
from app.services.ids.quiet import QuietHours, parse_quiet

LIMA = ZoneInfo("America/Lima")
IDLE = module.IdlePolling(after=120, poll_seconds=30)


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def at(day: int, hour: int) -> datetime:
    """Diciembre de 2026: el 7 es lunes y el 13, domingo."""
    return datetime(2026, 12, day, hour, tzinfo=LIMA)


def test_night_and_sunday_are_quiet() -> None:
    quiet = parse_quiet("20-7", "sun", "America/Lima", 120, 300)
    assert quiet is not None
    assert quiet.active(at(7, 22)) and quiet.active(at(8, 6))
    assert not quiet.active(at(8, 7)) and not quiet.active(at(9, 19))
    assert quiet.active(at(13, 12))
    assert quiet.active(datetime(2026, 12, 9, 2, tzinfo=ZoneInfo("UTC")))  # 21:00 en Lima
    day = parse_quiet("9-17", "", "America/Lima", 120, 300)
    assert day is not None and day.active(at(9, 10)) and not day.active(at(9, 18))


def test_empty_hours_turn_it_off_and_bad_values_stop_startup() -> None:
    assert parse_quiet(" ", "sun", "America/Lima", 120, 300) is None
    for hours, days in (("20", "sun"), ("25-7", "sun"), ("20-7", "domingo")):
        with pytest.raises(ValueError):
            parse_quiet(hours, days, "America/Lima", 120, 300)


def _monitor(days: range | tuple) -> tuple[module.IdMonitor, Clock]:
    clock = Clock()
    quiet = QuietHours(0, 0, frozenset(days), LIMA, 120, 300)
    client = AsyncMock()
    client.sheet_version.return_value = 7
    monitor = module.IdMonitor(
        client, True, 60, poll_seconds=5, idle=IDLE, clock=clock, quiet=quiet
    )
    return monitor, clock


def test_quiet_hours_slow_down_only_without_recent_changes() -> None:
    monitor, clock = _monitor(range(7))  # siempre en horario de descanso
    assert monitor._poll_step() == 5 and monitor._interval() == 60  # cambio reciente
    clock.now += 121
    assert monitor._poll_step() == 120 and monitor._interval() == 300
    monitor._changed_at = clock.now  # alguien trabaja de noche: ritmo normal
    assert monitor._poll_step() == 5 and monitor._interval() == 60
    awake, other = _monitor(())  # nunca en horario de descanso: como antes
    other.now += 121
    assert awake._poll_step() == 30 and awake._interval() == 60


async def test_quiet_wait_polls_every_two_minutes(monkeypatch) -> None:
    monitor, clock = _monitor(range(7))
    slept = []

    async def fake_sleep(seconds: float) -> None:
        slept.append(seconds)
        clock.now += seconds

    monkeypatch.setattr(module.asyncio, "sleep", fake_sleep)
    clock.now += 121
    await monitor._wait(quick=False)
    assert slept == [120, 120, 120]  # ciclo a los 300 s, con consultas cada 120 s

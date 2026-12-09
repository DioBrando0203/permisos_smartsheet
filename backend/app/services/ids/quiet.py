"""Horario de descanso del monitor: consulta más lenta de noche y los domingos (SPEC-B21 CA-08).

Sólo alarga las esperas cuando no hubo cambios recientes; el monitor nunca deja de mirar.
"""

from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo

_DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


@dataclass(frozen=True)
class QuietHours:
    """De `start` a `end` (horas locales; puede cruzar la medianoche) y los días enteros `days`."""

    start: int
    end: int
    days: frozenset[int]
    zone: ZoneInfo
    poll_seconds: float
    interval_seconds: float

    def active(self, now: datetime | None = None) -> bool:
        local = (now or datetime.now(self.zone)).astimezone(self.zone)
        if local.weekday() in self.days:
            return True
        if self.start == self.end:
            return False
        if self.start < self.end:
            return self.start <= local.hour < self.end
        return local.hour >= self.start or local.hour < self.end


def parse_quiet(
    hours: str, days: str, zone: str, poll_seconds: float, interval_seconds: float
) -> QuietHours | None:
    """`20-7` y `sun` (o `sat,sun`); horas vacías apagan el descanso.

    Un valor inválido corta el arranque con ValueError: mejor saberlo al desplegar que
    descubrir de noche que el monitor no hace lo configurado.
    """
    if not hours.strip():
        return None
    start, _, end = hours.partition("-")
    first, last = int(start), int(end)
    if not (0 <= first <= 23 and 0 <= last <= 23):
        raise ValueError("IDS_MONITOR_QUIET_HOURS: horas de 0 a 23, por ejemplo 20-7")
    names = [day.strip().lower() for day in days.split(",") if day.strip()]
    unknown = [day for day in names if day not in _DAYS]
    if unknown:
        raise ValueError(f"IDS_MONITOR_QUIET_DAYS: días desconocidos {unknown}; use mon a sun")
    return QuietHours(
        first,
        last,
        frozenset(_DAYS.index(day) for day in names),
        ZoneInfo(zone),
        max(1.0, poll_seconds),
        max(1.0, interval_seconds),
    )

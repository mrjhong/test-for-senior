from __future__ import annotations

from datetime import UTC, tzinfo
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def obtener_zona_horaria(nombre_zona: str) -> tzinfo:
    try:
        return ZoneInfo(nombre_zona)
    except ZoneInfoNotFoundError:
        return UTC

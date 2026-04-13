from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(slots=True)
class User:
    identificador: int
    nombre: str
    zona_horaria: str = "UTC"
    canales_habilitados: set[str] = field(default_factory=set)
    email: str | None = None
    telefono: str | None = None
    token_push: str | None = None


@dataclass(slots=True)
class Notification:
    titulo: str
    mensaje: str
    metadata: dict[str, Any] = field(default_factory=dict)
    fecha_envio: datetime | None = None

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .tipos import Registro


@dataclass(slots=True)
class RegistroErrores:
    errores: list[dict[str, Any]] = field(default_factory=list)

    def registrar(self, etapa: str, registro: Registro, error: Exception) -> None:
        self.errores.append(
            {
                "etapa": etapa,
                "registro": registro,
                "error": str(error),
                "tipo_error": type(error).__name__,
            }
        )

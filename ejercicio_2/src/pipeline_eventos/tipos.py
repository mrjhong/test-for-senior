from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any

Registro = dict[str, Any]
PasoPipeline = Callable[[Iterable[Registro]], Iterable[Registro]]

from __future__ import annotations

from collections.abc import Iterable, Iterator
from datetime import UTC, datetime, timedelta
from typing import Any

from .errores import RegistroErrores
from .tipos import Registro


def filtrar_registros_sin_event_type(
    registros: Iterable[Registro],
    registro_errores: RegistroErrores,
) -> Iterator[Registro]:
    for registro in registros:
        if "event_type" not in registro:
            registro_errores.registrar(
                "filtrar_registros_sin_event_type",
                registro,
                ValueError("Falta el campo event_type."),
            )
            continue
        yield registro


def normalizar_timestamps_a_utc(
    registros: Iterable[Registro],
    registro_errores: RegistroErrores,
) -> Iterator[Registro]:
    for registro in registros:
        try:
            timestamp_original = str(registro["ts"]).replace("Z", "+00:00")
            timestamp_utc = datetime.fromisoformat(timestamp_original).astimezone(UTC)
            yield {**registro, "ts": timestamp_utc.isoformat()}
        except Exception as error:  # noqa: BLE001
            registro_errores.registrar("normalizar_timestamps_a_utc", registro, error)


def enriquecer_con_metadata(registros: Iterable[Registro]) -> Iterator[Registro]:
    for registro in registros:
        identificador_usuario = registro.get("user_id")
        metadata = {
            "clave_evento": f"{registro['event_type']}:{identificador_usuario}",
            "tiene_usuario": identificador_usuario is not None,
            "longitud_evento": len(str(registro["event_type"])),
        }
        yield {**registro, "metadata": metadata}


def agregar_por_ventanas_de_cinco_minutos(
    registros: Iterable[Registro],
    registro_errores: RegistroErrores,
) -> Iterator[Registro]:
    inicio_ventana_actual: datetime | None = None
    acumulado_ventana: dict[str, Any] | None = None

    for registro in registros:
        try:
            instante = datetime.fromisoformat(str(registro["ts"]))
            inicio_ventana = instante.replace(
                minute=(instante.minute // 5) * 5,
                second=0,
                microsecond=0,
            )
        except Exception as error:  # noqa: BLE001
            registro_errores.registrar(
                "agregar_por_ventanas_de_cinco_minutos", registro, error
            )
            continue

        if inicio_ventana_actual != inicio_ventana:
            if acumulado_ventana is not None:
                yield normalizar_salida_ventana(acumulado_ventana)
            inicio_ventana_actual = inicio_ventana
            acumulado_ventana = {
                "inicio_ventana": inicio_ventana.isoformat(),
                "fin_ventana": (inicio_ventana + timedelta(minutes=5)).isoformat(),
                "total_eventos": 0,
                "por_tipo": {},
                "usuarios_unicos": set(),
            }

        assert acumulado_ventana is not None
        acumulado_ventana["total_eventos"] += 1
        acumulado_ventana["por_tipo"][registro["event_type"]] = (
            acumulado_ventana["por_tipo"].get(registro["event_type"], 0) + 1
        )
        if registro.get("user_id") is not None:
            acumulado_ventana["usuarios_unicos"].add(registro["user_id"])

    if acumulado_ventana is not None:
        yield normalizar_salida_ventana(acumulado_ventana)


def normalizar_salida_ventana(acumulado_ventana: dict[str, Any]) -> dict[str, Any]:
    return {
        **acumulado_ventana,
        "usuarios_unicos": sorted(acumulado_ventana["usuarios_unicos"]),
    }

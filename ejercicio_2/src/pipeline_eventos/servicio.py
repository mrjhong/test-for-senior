from __future__ import annotations

from collections.abc import Iterable
from functools import reduce

from .errores import RegistroErrores
from .pasos import (
    agregar_por_ventanas_de_cinco_minutos,
    enriquecer_con_metadata,
    filtrar_registros_sin_event_type,
    normalizar_timestamps_a_utc,
)
from .tipos import PasoPipeline, Registro


def componer_pasos(pasos: list[PasoPipeline]) -> PasoPipeline:
    return reduce(
        lambda acumulado, paso: lambda flujo: paso(acumulado(flujo)),
        pasos,
        lambda flujo: flujo,
    )


class PipelineEventos:
    def __init__(self, pasos: list[PasoPipeline]) -> None:
        self.pasos = pasos

    def ejecutar(self, registros: Iterable[Registro]) -> Iterable[Registro]:
        paso_compuesto = componer_pasos(self.pasos)
        return paso_compuesto(registros)


def construir_pipeline(registro_errores: RegistroErrores) -> PipelineEventos:
    return PipelineEventos(
        pasos=[
            lambda registros: filtrar_registros_sin_event_type(
                registros, registro_errores
            ),
            lambda registros: normalizar_timestamps_a_utc(registros, registro_errores),
            enriquecer_con_metadata,
            lambda registros: agregar_por_ventanas_de_cinco_minutos(
                registros, registro_errores
            ),
        ]
    )

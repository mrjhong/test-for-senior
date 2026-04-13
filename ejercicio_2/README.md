# Ejercicio 2 - Pipeline de transformacion de datos

## Instalacion

```bash
pip install -r requirements.txt
```

## Como ejecutar

```bash
python pipeline_eventos.py
```

## Estructura

- `src/pipeline_eventos/tipos.py`: aliases de tipos.
- `src/pipeline_eventos/errores.py`: registro de errores.
- `src/pipeline_eventos/pasos.py`: pasos del pipeline.
- `src/pipeline_eventos/servicio.py`: composicion y orquestacion.
- `pipeline_eventos.py`: punto de entrada.

## Por que generadores y no listas

Use generadores porque permiten procesamiento lazy, registro por registro, sin cargar todo el stream en memoria. Eso reduce consumo de memoria y habilita trabajar con flujos grandes o potencialmente infinitos.

## Pasos implementados

1. Filtrado de registros sin `event_type`.
2. Normalizacion de timestamps a UTC.
3. Enriquecimiento con metadata calculada.
4. Agregacion en ventanas de 5 minutos.

## Tolerancia a fallos

Los errores se aislan por registro mediante `RegistroErrores`. Si un registro falla en alguna etapa, se registra el problema y el pipeline continua.

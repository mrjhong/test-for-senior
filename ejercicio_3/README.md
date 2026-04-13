# Ejercicio 3 - Cache TTL con limite de capacidad

## Instalacion

```bash
node -v
```

Este ejercicio no requiere paquetes externos. Se deja `requirements.txt` solo para mantener consistencia del entregable y `package.json` para la ejecucion con Node.js.

## Como ejecutar

```bash
node ttl_cache.js
```

## Estructura

- `src/cache/min_heap.js`: heap minimo para expiraciones.
- `src/cache/ttl_cache.js`: clase principal `TTLCache`.
- `ttl_cache.js`: demo ejecutable.

## Estructura usada para mantener el orden de expiracion

Use una combinacion de:

- `Map` para acceso O(1) por clave.
- `MinHeapExpiraciones` para identificar rapido la entrada que expira primero.

## Concurrencia en getOrFetch

Si dos llamadas simultaneas invocan `getOrFetch` con la misma clave, ambas comparten la misma promesa en `promesasEnCurso`. La demo incluida imprime cuantas veces se ejecuta `fetchFn` para mostrar que solo ocurre una vez.

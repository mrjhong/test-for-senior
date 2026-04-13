const { MinHeapExpiraciones } = require("./min_heap");

class TTLCache {
  constructor({ maxSize }) {
    if (!Number.isInteger(maxSize) || maxSize <= 0) {
      throw new Error("maxSize debe ser un entero positivo.");
    }

    this.maxSize = maxSize;
    this.entradas = new Map();
    this.heapExpiraciones = new MinHeapExpiraciones();
    this.promesasEnCurso = new Map();
  }

  get(clave) {
    this.#limpiarExpiradas();
    const entrada = this.entradas.get(clave);
    if (!entrada) {
      return null;
    }
    if (entrada.expiraEn <= Date.now()) {
      this.delete(clave);
      return null;
    }
    return entrada.valor;
  }

  set(clave, valor, ttl) {
    this.#validarTTL(ttl);
    const expiraEn = Date.now() + ttl;
    this.entradas.set(clave, { valor, expiraEn });
    this.heapExpiraciones.insertar({ clave, expiraEn });
    this.#aplicarCapacidad();
    return valor;
  }

  delete(clave) {
    return this.entradas.delete(clave);
  }

  async getOrFetch(clave, fetchFn, ttl) {
    const valorExistente = this.get(clave);
    if (valorExistente !== null) {
      return valorExistente;
    }

    if (this.promesasEnCurso.has(clave)) {
      return this.promesasEnCurso.get(clave);
    }

    const promesa = (async () => {
      try {
        const valor = await fetchFn();
        this.set(clave, valor, ttl);
        return valor;
      } finally {
        this.promesasEnCurso.delete(clave);
      }
    })();

    this.promesasEnCurso.set(clave, promesa);
    return promesa;
  }

  #validarTTL(ttl) {
    if (!Number.isFinite(ttl) || ttl <= 0) {
      throw new Error("ttl debe ser un numero mayor a cero.");
    }
  }

  #limpiarExpiradas() {
    const ahora = Date.now();
    while (true) {
      const minimo = this.heapExpiraciones.verMinimo();
      if (!minimo || minimo.expiraEn > ahora) {
        break;
      }

      this.heapExpiraciones.extraerMinimo();
      const entradaActual = this.entradas.get(minimo.clave);
      if (entradaActual && entradaActual.expiraEn === minimo.expiraEn) {
        this.entradas.delete(minimo.clave);
      }
    }
  }

  #aplicarCapacidad() {
    this.#limpiarExpiradas();
    while (this.entradas.size > this.maxSize) {
      const minimo = this.heapExpiraciones.extraerMinimo();
      if (!minimo) {
        break;
      }

      const entradaActual = this.entradas.get(minimo.clave);
      if (entradaActual && entradaActual.expiraEn === minimo.expiraEn) {
        this.entradas.delete(minimo.clave);
      }
    }
  }
}

module.exports = { TTLCache };

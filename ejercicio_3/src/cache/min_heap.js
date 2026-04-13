class MinHeapExpiraciones {
  constructor() {
    this.elementos = [];
  }

  verMinimo() {
    return this.elementos[0] ?? null;
  }

  insertar(elemento) {
    this.elementos.push(elemento);
    this.#flotar(this.elementos.length - 1);
  }

  extraerMinimo() {
    if (this.elementos.length === 0) {
      return null;
    }

    const minimo = this.elementos[0];
    const ultimo = this.elementos.pop();
    if (this.elementos.length > 0 && ultimo) {
      this.elementos[0] = ultimo;
      this.#hundir(0);
    }
    return minimo;
  }

  #flotar(indiceActual) {
    let indice = indiceActual;
    while (indice > 0) {
      const indicePadre = Math.floor((indice - 1) / 2);
      if (this.elementos[indicePadre].expiraEn <= this.elementos[indice].expiraEn) {
        break;
      }
      [this.elementos[indicePadre], this.elementos[indice]] = [
        this.elementos[indice],
        this.elementos[indicePadre],
      ];
      indice = indicePadre;
    }
  }

  #hundir(indiceActual) {
    let indice = indiceActual;
    while (true) {
      const indiceIzquierdo = indice * 2 + 1;
      const indiceDerecho = indice * 2 + 2;
      let indiceMasPequenio = indice;

      if (
        indiceIzquierdo < this.elementos.length &&
        this.elementos[indiceIzquierdo].expiraEn < this.elementos[indiceMasPequenio].expiraEn
      ) {
        indiceMasPequenio = indiceIzquierdo;
      }

      if (
        indiceDerecho < this.elementos.length &&
        this.elementos[indiceDerecho].expiraEn < this.elementos[indiceMasPequenio].expiraEn
      ) {
        indiceMasPequenio = indiceDerecho;
      }

      if (indiceMasPequenio === indice) {
        break;
      }

      [this.elementos[indice], this.elementos[indiceMasPequenio]] = [
        this.elementos[indiceMasPequenio],
        this.elementos[indice],
      ];
      indice = indiceMasPequenio;
    }
  }
}

module.exports = { MinHeapExpiraciones };

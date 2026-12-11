#!/usr/bin/env python3
"""Genera un manifiesto SHA-256 de una carpeta para verificar una copia.

Uso:
    python3 manifiesto_integridad.py /ruta/a/la/carpeta

Imprime una línea por archivo: hash y ruta relativa. Guardando esa salida,
se puede repetir el proceso después y comparar si algún archivo cambió.
Solo lee archivos; no los modifica.
"""

import hashlib
import sys
from pathlib import Path


def sha256(ruta: Path) -> str:
    resumen = hashlib.sha256()
    with ruta.open("rb") as archivo:
        for bloque in iter(lambda: archivo.read(1024 * 1024), b""):
            resumen.update(bloque)
    return resumen.hexdigest()


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2

    carpeta = Path(sys.argv[1])
    if not carpeta.is_dir():
        print(f"No es una carpeta: {carpeta}", file=sys.stderr)
        return 1

    for ruta in sorted(carpeta.rglob("*")):
        if ruta.is_file():
            print(f"{sha256(ruta)}  {ruta.relative_to(carpeta)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

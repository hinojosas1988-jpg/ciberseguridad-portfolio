#!/usr/bin/env python3
"""Comprueba la fecha de caducidad del certificado TLS de dominios propios.

Uso:
    python3 comprobar_certificado_ssl.py ejemplo.com www.ejemplo.com

Solo usa la biblioteca estándar de Python. No modifica nada en el servidor.
"""

import socket
import ssl
import sys
from datetime import datetime, timezone


def dias_para_caducar(dominio: str, puerto: int = 443) -> int:
    contexto = ssl.create_default_context()
    with socket.create_connection((dominio, puerto), timeout=10) as conexion:
        with contexto.wrap_socket(conexion, server_hostname=dominio) as tls:
            certificado = tls.getpeercert()

    caducidad = datetime.strptime(
        certificado["notAfter"], "%b %d %H:%M:%S %Y %Z"
    ).replace(tzinfo=timezone.utc)
    return (caducidad - datetime.now(timezone.utc)).days


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__.strip())
        return 2

    for dominio in sys.argv[1:]:
        try:
            dias = dias_para_caducar(dominio)
        except Exception as error:  # Se informa y se sigue con el siguiente.
            print(f"{dominio}: ERROR - {error}")
            continue

        estado = "OK" if dias > 30 else "REVISAR"
        print(f"{dominio}: caduca en {dias} días [{estado}]")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

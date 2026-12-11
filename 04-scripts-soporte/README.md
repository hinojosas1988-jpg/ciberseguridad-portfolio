# Scripts de soporte y sistemas

Scripts pequeños, defensivos y de administración, pensados para sistemas propios o con autorización. Solo usan la biblioteca estándar de Python 3.

## 1. Comprobar caducidad de certificados SSL/TLS

`comprobar_certificado_ssl.py` consulta el certificado de uno o varios dominios y avisa si caduca en 30 días o menos. Sirve para evitar el fallo típico de una web o un acceso remoto que deja de funcionar porque nadie renovó el certificado.

```bash
python3 comprobar_certificado_ssl.py ejemplo.com www.ejemplo.com
```

Salida de ejemplo:

```text
ejemplo.com: caduca en 74 días [OK]
www.ejemplo.com: caduca en 12 días [REVISAR]
```

Limitación: comprueba la caducidad, no la configuración completa de TLS.

## 2. Manifiesto de integridad de una copia

`manifiesto_integridad.py` genera el hash SHA-256 de cada archivo de una carpeta. Guardando la salida se puede comprobar después si una copia de seguridad sigue intacta o si algún archivo cambió.

```bash
python3 manifiesto_integridad.py /ruta/a/la/copia > manifiesto.txt
```

Limitación: detecta cambios, pero no repara archivos ni sustituye a probar la restauración de la copia.

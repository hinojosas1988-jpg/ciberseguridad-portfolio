# Auditoría perimetral en laboratorio

Reproducción, con datos ficticios, del flujo de auditoría externa que practiqué en 2026: reconocimiento, escaneo, análisis web, revisión de accesos remotos e informe con plan de hardening.

## Flujo

1. **Reconocimiento pasivo / OSINT**: inventario de activos expuestos, subdominios y certificados públicos con Censys.
2. **Escaneo activo**: puertos y versiones de servicios con Nmap, solo sobre el laboratorio propio.
3. **Análisis web/CMS**: temas, plugins, usuarios expuestos y versiones con WPScan; cruce con CVE conocidos.
4. **SSL/TLS**: validez, cadena de certificados y configuración débil.
5. **Rate limiting**: comprobación de límites en accesos web frente a fuerza bruta y DoS.
6. **Perímetro y accesos remotos**: paneles de administración expuestos, VPN, SSH y firewall.
7. **Informe**: hallazgos por criticidad e impacto, evidencias y mitigaciones.

## Ejemplo de hallazgo (ficticio)

| Hallazgo | Criticidad | Evidencia en laboratorio | Mitigación |
|---|---|---|---|
| Panel de administración accesible desde Internet | Alta | Puerto de gestión respondiendo en el host de laboratorio | Restringir por VPN e IPs autorizadas |
| SSH expuesto sin restricción | Alta | Servicio SSH visible en el escaneo | Claves, desactivar contraseña, lista blanca y fail2ban |
| Plugin WordPress desactualizado con CVE | Media | Versión detectada cruzada con CVE | Actualizar, retirar plugins sin uso y activar actualizaciones |
| Certificado SSL/TLS débil o caducado | Media | Revisión de cadena y protocolos | Renovar, TLS 1.2+ y redirección HTTPS |
| Sin rate limiting en login | Media | Peticiones repetidas sin bloqueo en laboratorio | Límite de intentos, captcha y bloqueo temporal |

## Qué demuestra

Metodología, criterio para priorizar por impacto y capacidad de convertir hallazgos técnicos en un plan de hardening entendible para la empresa.

# Resumen anonimizado de auditorías perimetrales

> Resumen de portfolio basado en experiencia práctica de 2026. No contiene nombres de empresas, dominios, direcciones IP, usuarios, capturas ni hallazgos atribuibles a un activo real. Los tipos de hallazgo se describen de forma genérica y el informe público de este repositorio usa un laboratorio ficticio.

## Volumen de trabajo

- 13 informes técnicos de auditoría externa y perimetral.
- 110 páginas en total.
- Activos web, accesos remotos, firewall/VPN y servicios expuestos.

## Metodología aplicada

- Reconocimiento pasivo y OSINT, inventario de exposición y certificados.
- Escaneo de puertos y detección de versiones con Nmap.
- Identificación de tecnologías web y análisis WordPress con WPScan.
- Cruce de versiones con vulnerabilidades y CVE conocidos.
- Revisión de cabeceras de seguridad, SSL/TLS y divulgación de información.
- Fuzzing de directorios y comprobación de archivos sensibles.
- Revisión de formularios: enumeración de usuarios, validación de entradas y XSS reflejado.
- Análisis de SSH, VPN, firewall e interfaces de administración expuestas.
- Clasificación de hallazgos por criticidad e impacto y recomendaciones de hardening.

## Tipos de hallazgo trabajados

- Interfaces de administración y accesos remotos expuestos.
- SSH accesible sin restricción suficiente de origen.
- Software y plugins desactualizados o fuera de ciclo de vida.
- Divulgación de versiones y enumeración de usuarios.
- XML-RPC activo y riesgo de abuso en accesos web.
- Ausencia o debilidad de rate limiting.
- Configuración SSL/TLS y cabeceras de seguridad mejorables.
- Posible exposición de archivos de configuración o repositorios.
- Controles correctos verificados: mensajes de error genéricos y escape de salida frente a XSS.

## Qué demuestra este trabajo

Capacidad para seguir un flujo completo de auditoría, correlacionar evidencias de varias herramientas, distinguir un control correcto de una debilidad, explicar el impacto para la empresa y proponer mitigaciones priorizadas.

## Mejoras que aplicaría en informes futuros

- Plantilla única con resumen ejecutivo, alcance, metodología, hallazgos, evidencias y plan de remediación.
- Severidad justificada con CVSS o una escala propia definida.
- Separar hechos comprobados, inferencias y riesgos teóricos.
- Evitar conclusiones fuertes a partir de una sola respuesta HTTP.
- Verificación posterior de cada mitigación.

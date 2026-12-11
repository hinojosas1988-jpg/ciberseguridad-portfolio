# Informe de auditoría perimetral — Laboratorio ficticio

> Documento de portfolio. Todos los activos, direcciones y hallazgos son ficticios y proceden de un laboratorio propio. No contiene datos de ninguna empresa ni cliente real.

## 1. Resumen ejecutivo

Se realizó una auditoría externa y perimetral de un laboratorio que simula una pequeña empresa con web pública, acceso remoto y cámaras IP. Se identificaron cinco hallazgos: dos de criticidad alta, dos media y uno baja. El riesgo principal es la exposición de servicios de administración a Internet.

La recomendación prioritaria es restringir la administración a VPN e IPs autorizadas, endurecer SSH y actualizar los componentes web antes de ampliar cualquier acceso remoto.

## 2. Alcance y reglas

- Activos: `www.laboratorio.example`, `vpn.laboratorio.example` y red interna de laboratorio `192.168.56.0/24`.
- Pruebas autorizadas solo sobre el laboratorio propio.
- Sin explotación destructiva, sin denegación de servicio y sin acceso a datos personales.
- Objetivo: identificar exposición, priorizar por impacto y proponer mitigaciones.

## 3. Metodología

1. Reconocimiento pasivo y mapeo de exposición: activos, subdominios y certificados públicos.
2. Escaneo de puertos y versiones de servicios en el laboratorio.
3. Análisis web/CMS y cruce de versiones con CVE conocidos.
4. Revisión SSL/TLS y de límites de intentos en accesos web.
5. Revisión de perímetro: firewall, VPN, SSH y paneles de administración.
6. Clasificación por criticidad e impacto y plan de hardening.

## 4. Hallazgos

| ID | Hallazgo ficticio | Criticidad | Impacto | Mitigación |
|---|---|---|---|---|
| LAB-01 | Panel de administración accesible desde Internet | Alta | Un atacante puede probar credenciales o explotar fallos del panel | Solo VPN e IPs autorizadas; MFA |
| LAB-02 | SSH expuesto sin restricción de origen | Alta | Fuerza bruta y acceso no autorizado | Claves, sin contraseña, lista blanca, registro y bloqueo |
| LAB-03 | Plugin WordPress desactualizado con CVE conocido | Media | Compromiso web según el CVE | Actualizar o retirar; actualizaciones automáticas |
| LAB-04 | Sin rate limiting en el login web | Media | Fuerza bruta y abuso del servicio | Límite de intentos, bloqueo temporal y captcha |
| LAB-05 | Configuración TLS mejorable | Baja | Menor protección del tráfico | TLS 1.2+, cadena correcta y HSTS |

## 5. Detalle de un hallazgo

### LAB-02 — SSH expuesto sin restricción de origen

**Evidencia en laboratorio:** el escaneo del host ficticio muestra el servicio SSH accesible desde la red de pruebas sin lista blanca.

**Riesgo:** cualquier origen puede intentar autenticarse. Si además se permite contraseña, el riesgo de fuerza bruta aumenta.

**Mitigación recomendada:**

- Permitir SSH solo desde VPN o IPs de administración.
- Autenticación por clave y desactivación del acceso por contraseña.
- Desactivar el acceso directo de root.
- Registrar intentos fallidos y aplicar bloqueo temporal.
- Revisar usuarios con acceso y retirar los que no lo necesiten.

**Verificación:** repetir el escaneo desde un origen no autorizado y comprobar que SSH ya no responde; probar después el acceso legítimo por VPN.

## 6. Plan de remediación

### Primeras 48 horas

- Restringir paneles de administración y SSH.
- Activar MFA donde sea posible.
- Actualizar el plugin vulnerable o retirarlo.

### Primeras 2 semanas

- Rate limiting en accesos web.
- Revisión de usuarios, claves y accesos remotos.
- Corrección TLS y renovación de certificados si procede.

### Primer mes

- Segmentar cámaras IP en una red separada.
- Revisar copias de seguridad y probar una restauración.
- Repetir la auditoría del laboratorio y cerrar hallazgos con evidencia.

## 7. Conclusión

El laboratorio no necesita herramientas más caras para mejorar mucho: necesita cerrar la administración a Internet, actualizar lo expuesto y controlar quién entra por VPN/SSH. Esas tres medidas reducen el riesgo principal y dejan una base razonable para seguir con monitorización SOC.

## 8. Limitaciones

Es un laboratorio ficticio y reducido. No sustituye una auditoría real, no prueba todos los controles internos y no incluye pruebas destructivas ni ingeniería social.

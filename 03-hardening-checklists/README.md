# Checklists de hardening

## Accesos remotos y SSH

- [ ] Administración solo por VPN o IPs autorizadas
- [ ] SSH con claves, sin acceso por contraseña
- [ ] Desactivar login directo de root
- [ ] Cerrar puertos de administración innecesarios
- [ ] Registrar y revisar intentos fallidos
- [ ] Actualizar firmware y servicios expuestos

## WordPress

- [ ] Actualizar núcleo, temas y plugins
- [ ] Retirar plugins y temas sin uso
- [ ] Ocultar enumeración de usuarios cuando sea posible
- [ ] Rate limiting y protección del login
- [ ] Copias de seguridad probadas
- [ ] HTTPS con TLS 1.2 o superior

## Cámaras IP en pequeños negocios

- [ ] Cambiar credenciales por defecto
- [ ] Red o VLAN separada para cámaras
- [ ] Sin acceso directo desde Internet si no es imprescindible
- [ ] Acceso remoto por VPN o plataforma segura del fabricante
- [ ] Firmware actualizado
- [ ] Grabación y revisión periódica de que las cámaras graban

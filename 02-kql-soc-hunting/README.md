# KQL para SOC: búsqueda de amenazas

Consultas KQL propias para Microsoft Sentinel y Defender XDR, creadas mientras preparo el SC-200. Cada consulta indica objetivo, tabla, técnica MITRE ATT&CK y cómo interpretarla.

## Consultas de ejemplo

### 1. Inicios de sesión fallidos repetidos

Objetivo: detectar posible fuerza bruta contra una cuenta.

```kusto
SigninLogs
| where TimeGenerated > ago(24h)
| where ResultType != 0
| summarize Intentos = count(), IPs = dcount(IPAddress) by UserPrincipalName
| where Intentos >= 20
| order by Intentos desc
```

MITRE ATT&CK: T1110 Brute Force. Revisar si después hay un inicio correcto desde una IP nueva.

### 2. Procesos con PowerShell codificado

```kusto
DeviceProcessEvents
| where Timestamp > ago(7d)
| where ProcessCommandLine has_any ("-enc", "-encodedcommand", "frombase64string")
| project Timestamp, DeviceName, AccountName, FileName, ProcessCommandLine
```

MITRE ATT&CK: T1059.001 PowerShell. Contrastar con actividad legítima de administración.

### 3. Conexiones salientes a puertos poco habituales

```kusto
DeviceNetworkEvents
| where Timestamp > ago(24h)
| where RemotePort !in (80, 443, 53)
| summarize Conexiones = count() by DeviceName, RemoteIP, RemotePort
| order by Conexiones desc
```

Objetivo: priorizar revisión, no concluir infección solo por el puerto.

## Nota

Consultas de estudio creadas mientras preparo el SC-200. Antes de usarlas en un entorno real hay que adaptar tablas, campos y umbrales a ese entorno y contrastar cada alerta con actividad legítima.

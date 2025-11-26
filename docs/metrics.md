# Métricas del Proyecto

## Métricas de Proceso (Kanban)
- **Sprint 1 Throughput:** 3 Historias completadas (App, Infra Base, Logs).
- **Sprint 2 Throughput:** 3 Historias completadas (Hardening, Detección, Docs).
- **Incidencias:** 1 Bloqueo mayor (Abandono de integrante), resuelto por reasignación.

## Métricas Técnicas (Observabilidad)
Datos obtenidos durante las pruebas de carga del Sprint 2:

| Métrica | Valor | Observación |
|---------|-------|-------------|
| **Intentos de Login Fallidos** | 32 | Detectados en ventana de prueba de 1 min. |
| **IPs Bloqueadas/Detectadas** | 1 | IP Local (127.0.0.1) identificada correctamente. |
| **Tiempo de Detección** | < 1 seg | Tiempo de ejecución del script Python sobre logs. |
| **Status 200 vs 401** | 2 vs 32 | Predominancia de tráfico malicioso simulado. |
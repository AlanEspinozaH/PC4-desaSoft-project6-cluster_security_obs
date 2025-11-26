# Sprint Backlog – Sprint 2 (Seguridad y Análisis)

## Historia S2-H1 – Hardening de Infraestructura
- **Descripción:** Como SecOps, quiero asegurar que los pods no corran como root para mitigar riesgos de escape del contenedor.
- **Criterios de aceptación:**
  - `deployment.yaml` incluye `securityContext: runAsNonRoot: true`.
  - Se definen `resources.requests` y `limits` para CPU y Memoria.
  - El despliegue sigue funcionando tras aplicar las restricciones.
- **Responsable:** Estacio Rodolfo

## Historia S2-H2 – Detección de Anomalías (Fuerza Bruta)
- **Descripción:** Como Blue Team, quiero detectar automáticamente si una IP ha fallado el login más de 3 veces.
- **Criterios de aceptación:**
  - Script `observability/detect-anomalies.py` lee los logs JSON recolectados.
  - Identifica y alerta sobre IPs con >3 eventos `login_failed`.
  - Genera un reporte resumen en consola.
- **Responsable:** Turpo Junior

## Historia S2-H3 – Documentación de Respuesta a Incidentes
- **Descripción:** Como equipo, queremos documentar cómo actuar ante una alerta.
- **Criterios de aceptación:**
  - Se actualiza `README.md` o `docs/` con el procedimiento de guardia.
  - Se registran los riesgos conocidos en `risk-register.md`.
- **Responsable:** Espinoza Huaman Jose Alan
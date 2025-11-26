# Risk Register

| ID | Riesgo | Prob. | Impacto | Plan de Mitigación | Estado |
|----|--------|-------|---------|--------------------|--------|
| R1 | Minikube no levanta en WSL (Driver issue) | Medio | Alto | Usar `minikube start --driver=docker` y asegurar permisos de usuario. | Cerrado |
| R2 | Logs no persistentes (Pod efímero) | Alto | Medio | Implementar `collect-logs.sh` para extracción frecuente a disco local. | Mitigado |
| R3 | Falsos positivos en detección de anomalías | Medio | Bajo | Ajustar el umbral de intentos fallidos en `detect-anomalies.py` (actualmente >3). | Abierto |
| R4 | Exceso de consumo de recursos en host | Bajo | Medio | Definir `resources.limits` en el deployment para contener CPU/RAM. | Cerrado |
| R5 | Emergencias que pueden causar la ausencia de un integrante | Bajo | Alto | Redistribución de tareas: Estudiantes restantes asumen la responsabilidad | Mitigado |
# Visión – Cluster Security Observability

## Contexto
Equipo Blue Team que necesita observar la seguridad de un mini clúster K8s local
(sin herramientas externas), detectando errores HTTP y patrones de login sospechosos.

## Problema que resuelve
- Falta de visibilidad sobre intentos de acceso fallidos / errores 5xx.
- No existe un procedimiento simple de guardia para investigar incidentes.

## Alcance
- Aplicación Python containerizada desplegada en Minikube.
- Endpoints `/health`, `/login`, `/metrics`.
- Scripts para recolección de logs y métricas.
- Script `detect-anomalies.py` para análisis básico.

## Objetivos técnicos y de aprendizaje
- Practicar observabilidad básica orientada a seguridad en K8s.
- Diseñar scripts repetibles (Make + Bash).
- Reforzar buenas prácticas DevSecOps local-first.

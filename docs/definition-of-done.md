# Definition of Done (DoD)

Un ítem o historia se considera **Done** cuando:

1.  **Técnico:**
    - El código pasa el linter (si aplica) y no rompe el build.
    - Se puede desplegar con `make k8s-deploy` y el pod alcanza estado `Running`.
    - Los logs generados son **estrictamente JSON** (requisito de arquitectura).

2.  **Seguridad:**
    - La imagen Docker no usa usuario root (`runAsNonRoot: true`).
    - No existen credenciales hardcodeadas en el código.

3.  **Documentación:**
    - README actualizado con instrucciones de ejecución.
    - Evidencias de funcionamiento (capturas o logs) disponibles.
    - Script de pruebas (`make test`) ejecutado exitosamente.
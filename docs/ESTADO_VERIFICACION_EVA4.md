# Estado de verificación — EVA4

Fecha de ejecución: 16 de diciembre de 2026.

Proyecto acumulativo Gestor de Tareas, Programación Backend. Se conserva el modelo Task, la migración original y los scripts SQL. Los resultados siguientes se basan en las capturas de la ejecución local, no en estimaciones.

| Comprobación | Resultado observado |
| --- | --- |
| Entorno | Windows, Python 3.13.16, Django 5.2.20, DRF 3.18.3, mysqlclient 2.3.2 y drf-yasg 1.21.18 |
| Auditoría previa | Git sincronizado con commit EVA3 `24a241e`; `.env` excluido; migraciones aplicadas y sin cambios de modelo |
| Pruebas EVA4 | 32 pruebas, 3,204 s, resultado OK; eliminación de la base temporal `test_gestor_tareas_db` |
| Servidor | Inicio en http://127.0.0.1:8000/; system check sin problemas |
| Grupos | Administrador: ver, crear, editar, eliminar; Editor: ver, crear, editar; Lector: ver |
| Usuarios | Tres cuentas de demostración asignadas a sus grupos, sin staff ni superusuario |
| Login y logout | Redirecciones y acceso a recursos privados comprobados |
| Permisos web | Creación y edición autorizadas al Editor; eliminación denegada (403); lectura autorizada y creación denegada al Lector (403); eliminación autorizada al Administrador |
| API REST | Consulta autenticada exitosa; restricciones de escritura respaldadas por pruebas automatizadas |
| Swagger | Interfaz operativa, endpoints documentados y GET con respuesta 200 |
| ReDoc | Interfaz operativa con esquemas, parámetros y respuestas |
| Seguridad | Variables de entorno y exclusión de `.env` verificadas; no se publican credenciales reales |

## Evidencias y alcance

El [PDF EVA4](../Evidencias_EVA4_Christian_Saez.pdf) contiene las ocho categorías de evidencia solicitadas y la matriz de los 20 criterios. Las capturas del navegador y del servidor que fueron tomadas por separado se presentan identificadas. No se aporta una captura manual de POST denegado desde Swagger; esta restricción cuenta con cobertura automatizada. La calificación y la revisión individual corresponden al docente.

## Comprobaciones de entrega

Antes de entregar, verificar que el repositorio remoto contenga el código, README, requirements.txt, scripts SQL y PDF de ambas evaluaciones; comprobar que el docente tenga acceso y que `.env` real no esté rastreado. Entregar el `.env` por un canal privado autorizado. No se afirma aquí que el push final o el acceso del docente hayan sido comprobados.

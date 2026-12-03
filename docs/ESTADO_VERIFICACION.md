# Estado de verificación EVA3

## Verificación realizada el 3 de diciembre de 2026

Equipo del estudiante: Windows, entorno virtual con Python 3.13.16, Django 5.2.20, Django REST Framework 3.18.3 y mysqlclient 2.3.2.

| Comprobación | Resultado observado |
| --- | --- |
| `python manage.py check` | Sin problemas (0 silenciados) |
| Conexión a MySQL | Exitosa; base `gestor_tareas_db` |
| `makemigrations --check --dry-run` | No changes detected |
| `showmigrations` | Todas aplicadas, incluida tasks.0001_initial |
| `migrate` | No migrations to apply |
| `test -v 2` | 24 pruebas aprobadas, 0 fallos, 0 errores, 6,446 s |
| Base de pruebas | `test_gestor_tareas_db`, creada y eliminada por Django |
| Bienvenida y listado | GET 200 |
| Creación, edición y eliminación web | POST 302 seguido de GET 200, con mensajes de éxito |
| Detalle y formularios | GET 200 |
| API autenticada | GET /api/ y GET /api/tasks/ 200 |
| Acceso web anónimo | GET /tasks/ 302 al login |
| API sin autenticación | GET /api/tasks/ 403 |

La tarea de demostración ID 4 se creó, consultó, modificó y eliminó; permanecieron los dos registros previos. Las operaciones REST distintas del GET están cubiertas por las pruebas automatizadas, no se presentan como capturas manuales.

La revisión inicial del código fue estática en el entorno de preparación; la ejecución funcional se realizó posteriormente en Windows. El modelo y la migración originales se mantienen. El PDF [Evidencias EVA3](../Evidencias_EVA3_Christian_Saez.pdf) contiene las capturas de las comprobaciones.

La publicación en el repositorio existente debe verificarse con GitHub después del push. Las cinco preguntas oficiales y la entrega segura del .env se gestionan por separado conforme a las instrucciones del docente.

# Guía de reproducción de evidencias EVA3

Las evidencias obtenidas el 03/12/2026 están en el [PDF de entrega](../Evidencias_EVA3_Christian_Saez.pdf). La tabla siguiente es una guía de reproducción, no un registro de operaciones realizadas.

Ejecuta `python manage.py runserver` y conserva el terminal visible. Para cada operación captura la pantalla del navegador con su URL completa y el terminal con método, ruta y código HTTP. No muestres contraseña, `.env` ni datos privados. Si no caben las dos ventanas, toma dos capturas consecutivas del mismo paso y ponlas juntas en el PDF.

| Paso | Acción en navegador | Registro esperado (no evidencia real) |
| --- | --- | --- |
| 1 | Abrir bienvenida sin iniciar sesión `/` | GET / 200 |
| 2 | Intentar `/tasks/` sin sesión y ver login | GET /tasks/ 302; GET /login/?next=... 200 |
| 3 | Iniciar sesión | POST /login/ 302; GET /tasks/ 200 |
| 4 | Listado de tareas | GET /tasks/ 200 |
| 5 | Abrir Nueva tarea | GET /tasks/new/ 200 |
| 6 | Crear tarea `Preparar EVA3`, Alta, 2.50 horas, pendiente | POST /tasks/new/ 302; GET /tasks/ 200 |
| 7 | Ver detalle del registro creado | GET /tasks/ID/ 200 |
| 8 | Editar la tarea a `Preparar entrega EVA3`, Media, 3.00 horas, completada | GET /tasks/ID/edit/ 200; POST /tasks/ID/edit/ 302; GET /tasks/ 200 |
| 9 | Ver detalle actualizado | GET /tasks/ID/ 200 |
| 10 | Abrir confirmación Eliminar; cancelar una vez | GET /tasks/ID/delete/ 200; GET /tasks/ID/ 200 |
| 11 | Volver a Eliminar, confirmar; comprobar ausencia en listado | POST /tasks/ID/delete/ 302; GET /tasks/ 200 |
| 12 | Cerrar sesión y volver a intentar acceso a tareas | POST /logout/ 302; GET / 200; GET /tasks/ 302 |

El ID lo asigna MySQL, no lo presupongas. Usa una tarea nueva de prueba para evitar eliminar registros previos. El código 302 tras POST es la redirección esperada al listado; el 200 siguiente confirma que se renderiza la pantalla.

Evidencias acumulativas recomendadas: ejecución de `check`, `makemigrations --check --dry-run`, `migrate`, `test -v 2`, MySQL Workbench (tabla tasks_task, versión y permisos sin credenciales), API autenticada GET/POST/PUT/PATCH/DELETE, y repositorio actualizado. En cada captura web deben estar URL y logs.

El PDF final `Evidencias_EVA3_Christian_Saez.pdf` se encuentra en la raíz junto al README. Contiene capturas auténticas y registros HTTP. Los resultados observados se resumen en `ESTADO_VERIFICACION.md`.

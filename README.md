# Gestor de tareas — Programación Backend, EVA4

Continuación de EVA1, EVA2 y EVA3: Django 5.2, Django REST Framework y MySQL 8.4 LTS. El modelo `Task`, su migración, el serializer, el router y los scripts SQL se conservan; el ViewSet mantiene su contrato REST y agrega permisos. La EVA3 incorporó el CRUD web y autenticación. La EVA4 agrega autorización por grupos, permisos y documentación Swagger/OpenAPI y ReDoc.

## Inicio en Windows

Desde PowerShell, en la carpeta que contiene `manage.py`. Si ya tienes un entorno virtual y MySQL configurados en la EVA2, reutilízalos. No vuelvas a crear la base ni cambies la contraseña del usuario MySQL si ya funciona.

```powershell
# Solo si no existe un entorno virtual:
py -3.13 -m venv .venv
# Si ya existe, omite la línea anterior.
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copia el `.env` funcional de EVA2 a esta carpeta. Si no lo tienes, copia `.env.example` a `.env`, genera una clave Django con el comando siguiente y configura DB_PASSWORD con la contraseña real de MySQL. No publiques `.env`.

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
python manage.py check --database default
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py setup_roles
python manage.py test -v 2
```

Si es una instalación nueva, ejecuta los scripts SQL 01, 02 y 03 según `docs/INSTALACION_MYSQL_WINDOWS.md` antes de migrar. La cuenta de MySQL necesita también permisos sobre la base temporal de pruebas. Las migraciones de Django crean las tablas; no se necesita borrar ni recrear datos existentes.

Si no tienes una cuenta de acceso de Django, crea una (la contraseña no se mostrará mientras escribes):

```powershell
python manage.py createsuperuser
python manage.py runserver
```

Visita <http://127.0.0.1:8000/>. Usa la cuenta Django, no el usuario de MySQL. Si ya existe una cuenta Django, puedes iniciar sesión con ella. La cuenta de superusuario permite administrar usuarios y grupos. Los usuarios normales necesitan pertenecer a un grupo con permisos adecuados.

## Rutas web

| Ruta | Vista | Acceso |
| --- | --- | --- |
| `/` | WelcomeView | Público |
| `/login/` | LoginView | Público para autenticación |
| `/logout/` | LogoutView | POST con CSRF |
| `/tasks/` | TaskListView | view_task |
| `/tasks/new/` | TaskCreateView | view_task + add_task |
| `/tasks/<pk>/` | TaskDetailView | view_task |
| `/tasks/<pk>/edit/` | TaskUpdateView | view_task + change_task |
| `/tasks/<pk>/delete/` | TaskDeleteView | view_task + delete_task; GET confirma, POST elimina |
| `/about/` | AboutView | Autenticado |
| `/api/` y `/api/tasks/` | DRF Router y TaskViewSet | Autenticación; permisos CRUD en TaskViewSet |
| `/swagger/`, `/redoc/`, `/swagger.json` | drf-yasg | Autenticado |
| `/admin/` | Django Admin | Personal autorizado |

Todas las cinco CBV se implementan para `Task`, única entidad propia; no se omite ninguna. Las entidades internas de autenticación se administran mediante Django Admin y no forman parte del modelo de negocio. `TaskForm` define sus cuatro campos editables y widgets; fechas e ID son automáticos. LoginForm personaliza el formulario de autenticación.

## API acumulativa y seguridad

Se preserva el contrato JSON, modelo y rutas REST (GET, POST, PUT, PATCH, DELETE). La EVA4 aplica `TaskModelPermissions` al ViewSet, con permiso de lectura explícito y permisos de escritura por método. DRF usa sesiones y autenticación básica por defecto; consultar `docs/API.md` para pruebas locales. Los formularios incluyen CSRF, y las contraseñas se gestionan con el sistema de Django. El espacio de tareas es compartido por los usuarios con permiso de lectura; no hay propiedad individual de tareas porque se conserva el modelo original. No desplegar con DEBUG=True ni Basic Auth sin HTTPS.

## Entrega y verificación

- `docs/RUBRICA_CHECKLIST.md`: cobertura histórica de EVA3.
- `docs/EVIDENCIAS.md`: guía histórica de evidencias EVA3.
- `docs/GITHUB.md`: actualizar el repositorio existente sin perder historial.
- `docs/DEFENSA.md`: material histórico de estudio EVA3.
- `docs/ESTADO_VERIFICACION.md`: comprobaciones históricas de EVA3.
- `scripts/sql/`: scripts acumulativos de MySQL.

El [PDF de evidencias de la EVA3](Evidencias_EVA3_Christian_Saez.pdf) reúne las capturas del navegador y los registros del servidor obtenidos el 3 de diciembre de 2026.

## Resultados de verificación — 03/12/2026

- Entorno: Windows, Python 3.13.16, Django 5.2.20 y MySQL (`gestor_tareas_db`).
- `python manage.py check`: sin problemas detectados.
- Conexión MySQL: exitosa; migraciones aplicadas y sin cambios pendientes en el modelo.
- `python manage.py test -v 2`: 24 pruebas aprobadas, 0 fallos y 0 errores (6,446 s), en `test_gestor_tareas_db`.
- CRUD web: listado, detalle, creación, modificación y eliminación con confirmación verificados en navegador.
- API: GET autenticado 200; GET sin sesión 403; operaciones REST cubiertas por pruebas automatizadas.
- Acceso web sin sesión: redirección 302 al inicio de sesión.

Los resultados corresponden a la copia EVA3 ejecutada localmente. Las instrucciones de instalación permiten reproducirlos. Entregar `.env` por separado y de forma segura según indique el docente.


## EVA4: perfiles y documentación

Consulta [la guía EVA4](docs/EVA4.md) para configurar grupos, usuarios, permisos, rutas de documentación y evidencias. Los resultados de EVA3 anteriores son históricos y no constituyen verificación de EVA4.

## Resultados de verificación — EVA4 (16/12/2026)

- Entorno local: Windows, Python 3.13.16, Django 5.2.20, Django REST Framework 3.18.3, mysqlclient 2.3.2, MySQL y drf-yasg 1.21.18.
- `pip check` y comprobaciones Django sin errores durante la preparación del entorno; migraciones aplicadas y modelo original sin cambios pendientes antes de la actualización. El servidor EVA4 inició sin problemas detectados por Django.
- `python manage.py test -v 2`: 32 pruebas aprobadas, sin fallos ni errores (3,204 s); Django eliminó la base temporal `test_gestor_tareas_db` al finalizar.
- `setup_roles`: grupos Administrador, Editor y Lector con permisos CRUD diferenciados; asignaciones verificadas para `admin_eva4`, `editor_eva4` y `lector_eva4`, sin privilegios de staff ni superusuario.
- Demostración web: login y logout, acceso autorizado, creación y modificación como Editor, eliminación denegada al Editor (403), lectura autorizada y creación denegada al Lector (403), eliminación autorizada al Administrador.
- Swagger y ReDoc operativos; consulta GET desde Swagger con respuesta 200. Las restricciones de escritura de la API se respaldan mediante las pruebas automatizadas, no mediante una captura manual de POST denegado.
- Seguridad: `.env` excluido de Git, clave secreta y credenciales de conexión leídas desde variables de entorno. Entregar `.env` por separado mediante el canal privado autorizado por el docente.

El [PDF de evidencias EVA4](Evidencias_EVA4_Christian_Saez.pdf) reúne las capturas auténticas, registros HTTP y matriz de la rúbrica. Algunas capturas del navegador y terminal se obtuvieron por separado y se presentan juntas en el documento. La calificación corresponde al docente. Consultar [estado de verificación EVA4](docs/ESTADO_VERIFICACION_EVA4.md) para distinguir las comprobaciones ejecutadas y las pendientes de entrega.

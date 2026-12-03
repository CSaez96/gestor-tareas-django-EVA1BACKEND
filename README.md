# Gestor de tareas — Programación Backend, EVA3

Continuación de EVA1 y EVA2: Django 5.2, Django REST Framework y MySQL 8.4 LTS. El modelo `Task`, su migración, el serializer, el ViewSet, el router y los scripts SQL se conservan. La EVA3 incorpora un CRUD web mediante vistas genéricas de Django, formularios, navegación y autenticación.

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
python manage.py test -v 2
```

Si es una instalación nueva, ejecuta los scripts SQL 01, 02 y 03 según `docs/INSTALACION_MYSQL_WINDOWS.md` antes de migrar. La cuenta de MySQL necesita también permisos sobre la base temporal de pruebas. Las migraciones de Django crean las tablas; no se necesita borrar ni recrear datos existentes.

Si no tienes una cuenta de acceso de Django, crea una (la contraseña no se mostrará mientras escribes):

```powershell
python manage.py createsuperuser
python manage.py runserver
```

Visita <http://127.0.0.1:8000/>. Usa la cuenta Django, no el usuario de MySQL. Si ya existe una cuenta Django, puedes iniciar sesión con ella. La cuenta de superusuario facilita la demostración y permite acceder al administrador; no es requisito para usar el CRUD.

## Rutas web

| Ruta | Vista | Acceso |
| --- | --- | --- |
| `/` | WelcomeView | Público |
| `/login/` | LoginView | Público para autenticación |
| `/logout/` | LogoutView | POST con CSRF |
| `/tasks/` | TaskListView | Autenticado |
| `/tasks/new/` | TaskCreateView | Autenticado |
| `/tasks/<pk>/` | TaskDetailView | Autenticado |
| `/tasks/<pk>/edit/` | TaskUpdateView | Autenticado |
| `/tasks/<pk>/delete/` | TaskDeleteView | Autenticado: GET confirma, POST elimina |
| `/about/` | AboutView | Autenticado |
| `/api/` y `/api/tasks/` | DRF Router y TaskViewSet | Autenticado |
| `/admin/` | Django Admin | Personal autorizado |

Todas las cinco CBV se implementan para `Task`, única entidad propia; no se omite ninguna. Las entidades internas de autenticación se administran mediante Django Admin y no forman parte del modelo de negocio. `TaskForm` define sus cuatro campos editables y widgets; fechas e ID son automáticos. LoginForm personaliza el formulario de autenticación.

## API acumulativa y seguridad

Se preserva el contrato JSON, modelo y rutas REST (GET, POST, PUT, PATCH, DELETE). Se cambia únicamente el requisito de acceso: `IsAuthenticated` evita que un visitante anónimo eluda la protección web a través de la API. DRF usa sesiones y autenticación básica por defecto; consultar `docs/API.md` para pruebas locales. Los formularios incluyen CSRF, y las contraseñas se gestionan con el sistema de Django. El espacio de tareas es compartido por los usuarios autenticados; no hay propiedad individual de tareas porque se conserva el modelo original. No desplegar con DEBUG=True ni Basic Auth sin HTTPS.

## Entrega y verificación

- `docs/RUBRICA_CHECKLIST.md`: cobertura de los 20 criterios.
- `docs/EVIDENCIAS.md`: secuencia para capturar evidencias auténticas con URL y terminal.
- `docs/GITHUB.md`: actualizar el repositorio existente sin perder historial.
- `docs/DEFENSA.md`: material de estudio; las cinco preguntas oficiales aún no se han recibido.
- `docs/ESTADO_VERIFICACION.md`: alcance real de las comprobaciones.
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

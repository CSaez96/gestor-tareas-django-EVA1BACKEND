# EVA4 — Autenticación, autorización y OpenAPI

## Instalación y configuración

Con el entorno virtual activo y el `.env` local funcional:

```powershell
python -m pip install -r requirements.txt
python -m pip check
python manage.py check --database default
python manage.py migrate
python manage.py setup_roles
python manage.py test -v 2
python manage.py runserver
```

`setup_roles` crea/actualiza únicamente los tres grupos indicados, reemplaza sus permisos por los de la matriz y no crea usuarios ni modifica contraseñas. Repetir el comando es seguro para esa configuración. En `/admin/`, entrar con un superusuario existente (si no existe, ejecutar `python manage.py createsuperuser`). En Usuarios, crear tres cuentas normales de demostración con contraseñas propias, asignar un grupo por usuario y guardar. No activar staff ni superusuario en las cuentas de demostración. Verificar que no tengan permisos directos ni otros grupos. Los usuarios normales existentes sin permisos no podrán acceder a las tareas hasta asignarles un grupo. El superusuario conserva acceso completo.

| Grupo | Ver | Crear | Editar | Eliminar |
| --- | --- | --- | --- | --- |
| Administrador | Sí | Sí | Sí | Sí |
| Editor | Sí | Sí | Sí | No |
| Lector | Sí | No | No | No |

El grupo Administrador gestiona tareas; la administración de cuentas se reserva al superusuario u otro personal expresamente autorizado. Los datos siguen siendo compartidos; no existe propiedad por usuario. Las vistas web exigen login y permisos de modelo. Para escribir se exige también lectura; lo mismo en la API. Un usuario autenticado sin permiso obtiene 403; en web un visitante anónimo se redirige a login. La raíz de la API requiere autenticación; los recursos Task comprueban permisos específicos.

## Swagger / ReDoc

Iniciar sesión en `/login/` primero. Abrir `/swagger/`, `/redoc/` y `/swagger.json`. El esquema es OpenAPI 2.0 (Swagger), generado automáticamente desde ViewSet y serializer, con descripciones y respuestas adicionales. La documentación requiere autenticación y describe todos los endpoints aunque el usuario no pueda ejecutar todos los métodos. Swagger permite probar solicitudes. Para pruebas locales, usar Authorize con credenciales Django del perfil elegido, no MySQL. Para operaciones de escritura, una sesión activa puede tener prioridad sobre Basic Auth y exigir CSRF; usar la misma cuenta de sesión y verificar el resultado. Para pruebas REST reproducibles también está la API navegable en `/api/tasks/`. No usar Basic Auth sobre HTTP fuera de localhost; en producción usar HTTPS y `DJANGO_SECURE_COOKIES=True`. No incluir contraseñas en capturas.

## Guía de reproducción de evidencias EVA4

Las evidencias obtenidas el 16/12/2026 están en el [PDF de entrega](../Evidencias_EVA4_Christian_Saez.pdf). Esta sección es una guía de reproducción, no un registro de todas las operaciones ejecutadas. Guardar capturas con URL completa, página visible y registros de terminal.

1. Login: POST /login/ 302 y GET /tasks/ 200 con usuario autorizado.
2. Logout: POST /logout/ 302; volver a /tasks/ y observar 302 a login.
3. Acceso autorizado: Editor crea o edita una tarea de demostración; mostrar resultado y logs.
4. Acceso denegado: Editor entra directamente a /tasks/ID/delete/ (403); Lector a /tasks/new/ (403). No usar ID inventado. Confirmar API denegada (403) con Lector o Editor según operación.
5. Administración de grupos: /admin/auth/group/ con tres grupos.
6. Administración de permisos: detalle de grupos con permisos y usuarios asociados; no mostrar contraseñas.
7. Swagger: /swagger/ con GET, POST, PUT, PATCH, DELETE; ejecutar GET como usuario con lectura y mostrar respuesta 200. No mostrar encabezados de autenticación.
8. ReDoc: /redoc/ con parámetros, modelo y respuestas.
9. Complementarias: pip check, check, showmigrations, makemigrations --check --dry-run, pruebas, git check-ignore -v .env, git status, historial de commits.

## Seguridad y entrega

No subir `.env` ni `.venv`. Los `.env.example` contienen marcadores, no credenciales. Las variables se cargan en settings mediante python-dotenv. Conservar scripts SQL anteriores sin introducir contraseñas reales; entregar `.env` privado por canal autorizado y preferiblemente con credenciales exclusivas de evaluación. Verificar `git ls-files -- .env` (sin salida). El PDF de evidencias EVA4 se conserva en la raíz. Consultar los [resultados de ejecución](ESTADO_VERIFICACION_EVA4.md). Los archivos de evidencia EVA3 se mantienen.

**Estado de esta versión:** ejecución local comprobada el 16/12/2026: 32 pruebas aprobadas y ocho categorías de evidencia funcional respaldadas. Verificar la publicación remota y el acceso del docente como parte de la entrega.

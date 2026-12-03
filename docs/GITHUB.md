# Actualizar el repositorio existente

Repositorio indicado anteriormente: https://github.com/CSaez96/gestor-tareas-django-EVA1BACKEND (verificar URL y acceso antes de publicar). No se ha comprobado el estado remoto desde este entorno. Este ZIP no lleva `.git`: evita sustituir el historial auténtico por el historial reconstruido de la EVA2.

1. Conserva un respaldo de tu proyecto EVA2 y `.env` fuera de GitHub.
2. Abre la copia local que ya tiene `.git` y el repositorio remoto correcto, o clona el repositorio existente en una carpeta nueva.
3. Verifica `git status`, `git remote -v`, `git branch --show-current`; si tienes cambios locales o divergencias, no los sobrescribas: revísalos antes de copiar.
4. Copia el contenido del ZIP en esa copia (incluido `.gitignore`), sin sustituir el `.env` local ni `.git`. Borra solo estas tres plantillas antiguas si todavía existen: `templates/tasks/task_manager.html`, `templates/tasks/task_edit.html`, `templates/tasks/task_form_fields.html`.
5. Ejecuta las verificaciones del README y añade el PDF auténtico de evidencias junto al README.

```powershell
git status --short
git remote -v
git check-ignore .env
git ls-files -- .env
# El comando anterior debe devolver vacío: .env no debe estar versionado.
git add -A
git diff --cached --stat
git diff --cached --name-only
# Comprueba que no hay contraseñas ni archivos privados en los cambios.
git commit -m "EVA3: CRUD web con CBV, formularios y autenticacion"
git push origin main
```

Si tu rama real no es main, utiliza la rama correcta conforme a la entrega. No uses `--force`. Si `.env` ya estaba versionado, detente y revisa credenciales e historial; ignorarlo no elimina secretos de commits previos. No vuelvas a crear el repositorio. Verifica la URL y el último commit en GitHub antes de entregar.

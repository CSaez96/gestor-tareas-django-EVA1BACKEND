# API REST — EVA4

El contrato de EVA2 se conserva. Se exige autenticación y permisos CRUD para los recursos Task. Los ejemplos de escritura requieren el grupo Administrador o superusuario. Desde el navegador, inicia sesión en `/login/` y visita `/api/tasks/`; la sesión Django se comparte con DRF y los formularios de la interfaz navegable incluyen CSRF.

Pruebas PowerShell (solo localhost; no usar autenticación básica por HTTP en una red pública):

```powershell
$base = 'http://127.0.0.1:8000/api/tasks/'
$cred = Get-Credential -Message 'Cuenta Django (no MySQL)'
# PowerShell 7: -AllowUnencryptedAuthentication es únicamente para localhost.
$auth = @{ Authentication = 'Basic'; Credential = $cred; AllowUnencryptedAuthentication = $true }
Invoke-RestMethod @auth -Uri $base -Method Get
$tarea = Invoke-RestMethod @auth -Uri $base -Method Post -ContentType 'application/json' -Body '{"name":"Prueba API EVA3","priority":"Alta","hours":"2.50","completed":false}'
$id = $tarea.id
Invoke-RestMethod @auth -Uri "$base$id/" -Method Get
Invoke-RestMethod @auth -Uri "$base$id/" -Method Put -ContentType 'application/json' -Body '{"name":"Editar API","priority":"Media","hours":"3.00","completed":false}'
Invoke-RestMethod @auth -Uri "$base$id/" -Method Patch -ContentType 'application/json' -Body '{"completed":true}'
Invoke-RestMethod @auth -Uri "$base$id/" -Method Delete
```

En Windows PowerShell 5.1 utiliza preferentemente la API navegable o Postman con Basic Auth. No guardes contraseñas en scripts ni capturas.

Códigos esperados con autenticación: GET 200, POST 201, PUT/PATCH 200, DELETE 204, datos inválidos 400, ID inexistente 404 y métodos no soportados 405. Sin credenciales, DRF normalmente responde 403 con su configuración de sesiones predeterminada.

Campos: name (hasta 100 caracteres, no vacío), priority (Alta/Media/Baja), hours (6 dígitos, 2 decimales, no negativo), completed (booleano). ID y fechas son de solo lectura. Se conserva el serializer original, incluidos sus campos obligatorios y validaciones.


## Actualización EVA4
Los recursos Task requieren permisos de modelo además de autenticación: GET/HEAD/OPTIONS requieren view_task; POST añade add_task; PUT/PATCH añade change_task; DELETE añade delete_task. Consulta `EVA4.md` para perfiles y documentación Swagger/ReDoc.

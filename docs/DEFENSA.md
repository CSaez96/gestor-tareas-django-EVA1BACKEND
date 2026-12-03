# Preparación de la defensa

Estas son preguntas de estudio propuestas, no las cinco preguntas oficiales, que todavía no se han recibido.

- ¿Qué cambia entre FBV y CBV? Una CBV encapsula comportamientos reutilizables. Las vistas genéricas de Django resuelven operaciones comunes y se personalizan mediante atributos y métodos.
- ¿Cómo funciona ModelForm? Deriva los campos y validaciones del modelo; TaskForm define los campos editables explícitamente y personaliza sus widgets. CreateView y UpdateView utilizan este formulario para guardar datos.
- ¿Por qué se usa GET y POST en DeleteView? GET solo muestra la confirmación. POST, protegido por CSRF y autenticación, ejecuta la eliminación y redirige.
- ¿Cómo conviven la API y el CRUD web? Ambos usan el mismo modelo y base de datos, pero la API serializa JSON con DRF y la web renderiza HTML con CBV. Ambos requieren autenticación.
- ¿Cómo se configura la conexión? settings.py lee las variables de entorno y MySQL almacena los datos. Las migraciones mantienen el esquema; los scripts SQL crean la base y otorgan permisos.

Practica mostrando cada ruta, su clase en views.py y el registro HTTP real del servidor. Explica también que las tareas son compartidas entre cuentas autenticadas porque no se cambió el modelo.

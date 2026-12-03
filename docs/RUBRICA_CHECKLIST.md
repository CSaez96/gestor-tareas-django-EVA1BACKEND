# Rúbrica EVA3 — matriz de cobertura (60 puntos posibles)

La implementación fue verificada en Windows el 03/12/2026: 24 pruebas aprobadas, conexión MySQL exitosa y CRUD web comprobado. El puntaje final corresponde al docente.

| Subcriterio | Implementación / comprobación |
| --- | --- |
| 1.1 Modelo y migraciones | models.py y 0001_initial.py originales; check, migrate, makemigrations --check |
| 1.2 API REST | /api/tasks/; probar operaciones autenticadas |
| 1.3 Serializers | tasks/api/serializers.py original |
| 1.4 ViewSets y Router | tasks/api/views.py y urls.py originales |
| 1.5 Entorno | config/settings.py, .env.example, .env local |
| 2.1 ListView | TaskListView, /tasks/ |
| 2.2 DetailView | TaskDetailView, /tasks/ID/ |
| 2.3 CreateView | TaskCreateView, /tasks/new/ |
| 2.4 UpdateView | TaskUpdateView, /tasks/ID/edit/ |
| 2.5 DeleteView | TaskDeleteView, confirmación GET y eliminación POST |
| 2.6 URLs | tasks/urls.py y config/urls.py |
| 3.1 forms.py | TaskForm y LoginForm |
| 3.2 ModelForm | TaskForm, campos explícitos |
| 3.3 Widgets | TextInput, Select, NumberInput, CheckboxInput; atributos class, placeholder, min, max, step |
| 3.4 Separación | models, forms, views, templates y static separados |
| 4.1 Navegación | base.html, botones en list/detail/form/delete |
| 4.2 Bienvenida pública | WelcomeView, / |
| 4.3 Flujo CRUD | redirecciones, mensajes, cancelación, validación y autenticación |
| 5.1 Evidencias | [PDF de evidencias](../Evidencias_EVA3_Christian_Saez.pdf), con las cinco CBV y bienvenida |
| 5.2 Calidad | Capturas reales con URL y registros HTTP incluidos en el PDF |

Entregables adicionales: URL GitHub, SQL, .env por canal seguro y respuestas a cinco preguntas individuales (enunciados pendientes).

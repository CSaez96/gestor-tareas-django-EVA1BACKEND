from django.contrib import admin
from django.urls import include, path, re_path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework.permissions import IsAuthenticated
from tasks.views import custom_403, custom_404

api_patterns = [path("api/", include("tasks.api.urls"))]
schema_view = get_schema_view(
    openapi.Info(
        title="Gestor de tareas API", default_version="v1",
        description="API REST de EVA4. Acceso autenticado y permisos CRUD de Django. "
                    "Inicia sesión en el gestor antes de abrir la documentación.",
    ),
    public=True,  # Esquema completo; el acceso a la vista sigue protegido.
    permission_classes=[IsAuthenticated],
    patterns=api_patterns,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    *api_patterns,
    path("api-auth/", include("rest_framework.urls")),
    re_path(r"^swagger(?P<format>\.json|\.yaml)$", schema_view.without_ui(cache_timeout=0), name="schema-json"),
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
    path("", include("tasks.urls")),
]

handler403 = custom_403
handler404 = custom_404

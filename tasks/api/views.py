"""CRUD REST acumulativo con permisos por operación y documentación."""
from django.utils.decorators import method_decorator
from drf_yasg.utils import swagger_auto_schema
from rest_framework.viewsets import ModelViewSet

from tasks.models import Task
from .permissions import TaskModelPermissions
from .serializers import TaskSerializer


@method_decorator(name="list", decorator=swagger_auto_schema(
    operation_summary="Listar tareas", operation_description="Requiere permiso view_task.",
    responses={403: "Acceso denegado"}))
@method_decorator(name="retrieve", decorator=swagger_auto_schema(
    operation_summary="Consultar tarea", operation_description="Requiere permiso view_task.",
    responses={403: "Acceso denegado", 404: "Tarea inexistente"}))
@method_decorator(name="create", decorator=swagger_auto_schema(
    operation_summary="Crear tarea", operation_description="Requiere view_task y add_task.",
    responses={400: "Datos inválidos", 403: "Acceso denegado"}))
@method_decorator(name="update", decorator=swagger_auto_schema(
    operation_summary="Actualizar tarea", operation_description="Requiere view_task y change_task.",
    responses={400: "Datos inválidos", 403: "Acceso denegado", 404: "Tarea inexistente"}))
@method_decorator(name="partial_update", decorator=swagger_auto_schema(
    operation_summary="Actualizar parcialmente", operation_description="Requiere view_task y change_task.",
    responses={400: "Datos inválidos", 403: "Acceso denegado", 404: "Tarea inexistente"}))
@method_decorator(name="destroy", decorator=swagger_auto_schema(
    operation_summary="Eliminar tarea", operation_description="Requiere view_task y delete_task.",
    responses={403: "Acceso denegado", 404: "Tarea inexistente"}))
class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [TaskModelPermissions]

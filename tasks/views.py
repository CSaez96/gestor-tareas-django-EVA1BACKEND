"""Interfaz web de EVA4: vistas genéricas nativas de Django."""
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Count, Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import TaskForm
from .models import Task


class WelcomeView(TemplateView):
    template_name = "tasks/welcome.html"


class AboutView(LoginRequiredMixin, TemplateView):
    template_name = "tasks/about.html"


class TaskListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "tasks.view_task"
    model = Task
    context_object_name = "tasks"
    template_name = "tasks/task_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        stats = Task.objects.aggregate(total=Count("pk"), completed=Count("pk", filter=Q(completed=True)))
        total, completed = stats["total"], stats["completed"]
        context.update(total_tasks=total, completed_tasks=completed,
                       pending_tasks=total - completed,
                       completion_percentage=round(completed * 100 / total, 1) if total else 0)
        return context


class TaskDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "tasks.view_task"
    model = Task
    context_object_name = "task"
    template_name = "tasks/task_detail.html"


class TaskCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = ("tasks.view_task", "tasks.add_task")
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("task_manager")
    success_message = "Tarea creada correctamente."
    extra_context = {"page_title": "Nueva tarea", "submit_label": "Crear tarea"}


class TaskUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = ("tasks.view_task", "tasks.change_task")
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("task_manager")
    success_message = "Tarea actualizada correctamente."
    extra_context = {"page_title": "Editar tarea", "submit_label": "Guardar cambios"}


class TaskDeleteView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, DeleteView):
    permission_required = ("tasks.view_task", "tasks.delete_task")
    model = Task
    context_object_name = "task"
    template_name = "tasks/task_confirm_delete.html"
    success_url = reverse_lazy("task_manager")
    success_message = "Tarea eliminada correctamente."
    # La consulta GET muestra la confirmación; solo POST elimina.
    http_method_names = ["get", "post", "head", "options"]


def custom_404(request, exception):
    return render(request, "404.html", status=404)


def custom_403(request, exception):
    return render(request, "403.html", status=403)

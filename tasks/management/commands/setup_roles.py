"""Configura grupos reproducibles usando los permisos nativos de Task."""
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction


ROLES = {
    "Administrador": ("view_task", "add_task", "change_task", "delete_task"),
    "Editor": ("view_task", "add_task", "change_task"),
    "Lector": ("view_task",),
}


class Command(BaseCommand):
    help = "Crea o actualiza los tres grupos EVA4; no crea usuarios ni cambia contraseñas."

    @transaction.atomic
    def handle(self, *args, **options):
        for name, codenames in ROLES.items():
            permissions = list(Permission.objects.filter(
                content_type__app_label="tasks", content_type__model="task",
                codename__in=codenames,
            ))
            if len(permissions) != len(codenames):
                raise CommandError("Faltan permisos de Task. Ejecuta migrate primero.")
            group, _ = Group.objects.get_or_create(name=name)
            group.permissions.set(permissions)
            self.stdout.write(self.style.SUCCESS(f"{name}: {', '.join(codenames)}"))

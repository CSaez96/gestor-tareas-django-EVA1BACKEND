"""Pruebas adicionales EVA4: acceso real, grupos y documentación."""
import json
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from .models import Task
from .tests import new_task


class RoleTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("setup_roles", verbosity=0)
        cls.users = {}
        for name in ("Administrador", "Editor", "Lector", "SinGrupo"):
            user = get_user_model().objects.create_user(username=name)
            if name != "SinGrupo":
                user.groups.add(Group.objects.get(name=name))
            cls.users[name] = user
        cls.task = new_task()

    def test_grupos_idempotentes(self):
        call_command("setup_roles", verbosity=0)
        for name, count in (("Administrador", 4), ("Editor", 3), ("Lector", 1)):
            self.assertEqual(Group.objects.get(name=name).permissions.count(), count)

    def test_matriz_web(self):
        for name, allowed in (("Administrador", (True, True, True, True)),
                              ("Editor", (True, True, True, False)),
                              ("Lector", (True, False, False, False)),
                              ("SinGrupo", (False, False, False, False))):
            self.client.force_login(self.users[name])
            for (route, args), can in zip((("task_manager", []), ("task_create", []),
                    ("task_edit", [self.task.pk]), ("task_delete", [self.task.pk])), allowed):
                with self.subTest(role=name, route=route):
                    self.assertEqual(self.client.get(reverse(route, args=args)).status_code,
                                     200 if can else 403)
            self.assertEqual(self.client.get(reverse("task_detail", args=[self.task.pk])).status_code,
                             200 if allowed[0] else 403)

    def test_lector_no_puede_escribir_por_post(self):
        self.client.force_login(self.users["Lector"])
        payload = {"name": "No permitida", "priority": "Alta", "hours": "1"}
        for route, args in (("task_create", []), ("task_edit", [self.task.pk]),
                            ("task_delete", [self.task.pk])):
            self.assertEqual(self.client.post(reverse(route, args=args), payload).status_code, 403)
        self.assertEqual(Task.objects.count(), 1)
        self.task.refresh_from_db()
        self.assertEqual(self.task.name, "Preparar evaluación")

    def test_editor_no_puede_eliminar_web(self):
        self.client.force_login(self.users["Editor"])
        self.assertEqual(self.client.post(reverse("task_delete", args=[self.task.pk])).status_code, 403)
        self.assertTrue(Task.objects.filter(pk=self.task.pk).exists())

    def test_botones_lector(self):
        self.client.force_login(self.users["Lector"])
        response = self.client.get(reverse("task_manager"))
        for route, args in (("task_create", []), ("task_edit", [self.task.pk]), ("task_delete", [self.task.pk])):
            self.assertNotContains(response, reverse(route, args=args))

    def test_api_lector_y_sin_grupo(self):
        api = APIClient()
        listing, detail = reverse("task-list"), reverse("task-detail", args=[self.task.pk])
        api.force_authenticate(self.users["Lector"])
        self.assertEqual(api.get(listing).status_code, 200)
        self.assertEqual(api.get(detail).status_code, 200)
        for method, url in (("post", listing), ("put", detail), ("patch", detail), ("delete", detail)):
            self.assertEqual(getattr(api, method)(url, {}, format="json").status_code, 403)
        api.force_authenticate(self.users["SinGrupo"])
        self.assertEqual(api.get(listing).status_code, 403)
        self.assertEqual(api.get(detail).status_code, 403)
        self.assertEqual(Task.objects.count(), 1)

    def test_api_editor_crea_edita_no_elimina(self):
        api = APIClient()
        api.force_authenticate(self.users["Editor"])
        response = api.post(reverse("task-list"), {"name": "Editor", "priority": "Alta", "hours": "1"}, format="json")
        self.assertEqual(response.status_code, 201)
        detail = reverse("task-detail", args=[response.data["id"]])
        self.assertEqual(api.patch(detail, {"name": "Actualizada"}, format="json").status_code, 200)
        self.assertEqual(api.delete(detail).status_code, 403)
        self.assertEqual(Task.objects.count(), 2)

    def test_documentacion_autenticada(self):
        for url in ("/swagger/", "/redoc/", "/swagger.json"):
            self.assertEqual(self.client.get(url).status_code, 403)
        self.client.force_login(self.users["Lector"])
        for url in ("/swagger/", "/redoc/"):
            self.assertEqual(self.client.get(url).status_code, 200)
        response = self.client.get("/swagger.json", HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        schema = json.loads(response.content)
        self.assertEqual(schema["swagger"], "2.0")
        listing = next(v for k, v in schema["paths"].items() if k.rstrip("/").endswith("/tasks"))
        detail = next(v for k, v in schema["paths"].items() if "/tasks/" in k and "{" in k)
        self.assertTrue({"get", "post"}.issubset(listing))
        self.assertTrue({"get", "put", "patch", "delete"}.issubset(detail))
        self.assertIn("403", listing["post"]["responses"])

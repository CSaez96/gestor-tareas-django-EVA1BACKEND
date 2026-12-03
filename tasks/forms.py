from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ("name", "priority", "hours", "completed")
        labels = {"name": "Nombre de la tarea", "priority": "Prioridad",
                  "hours": "Horas estimadas", "completed": "Tarea completada"}
        widgets = {
            "name": forms.TextInput(attrs={"class": "control", "placeholder": "Ej. Estudiar Django", "maxlength": 100}),
            "priority": forms.Select(attrs={"class": "control"}),
            "hours": forms.NumberInput(attrs={"class": "control", "step": "0.01", "min": "0", "max": "9999.99", "placeholder": "Ej. 2.50"}),
            "completed": forms.CheckboxInput(attrs={"class": "check-control"}),
        }

    def clean_name(self):
        value = self.cleaned_data["name"].strip()
        if not value:
            raise forms.ValidationError("El nombre no puede estar vacío.")
        return value


class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Usuario", widget=forms.TextInput(attrs={"class": "control", "autocomplete": "username", "placeholder": "Tu usuario", "autofocus": True}))
    password = forms.CharField(label="Contraseña", strip=False, widget=forms.PasswordInput(attrs={"class": "control", "autocomplete": "current-password", "placeholder": "Tu contraseña"}))

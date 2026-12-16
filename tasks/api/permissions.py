"""Los permisos de modelo se aplican también a las solicitudes HTTP."""
from rest_framework.permissions import DjangoModelPermissions


class TaskModelPermissions(DjangoModelPermissions):
    # DRF no exige view por defecto para GET; aquí sí se exige.
    perms_map = {
        "GET": ["%(app_label)s.view_%(model_name)s"],
        "HEAD": ["%(app_label)s.view_%(model_name)s"],
        "OPTIONS": ["%(app_label)s.view_%(model_name)s"],
        "POST": ["%(app_label)s.view_%(model_name)s", "%(app_label)s.add_%(model_name)s"],
        "PUT": ["%(app_label)s.view_%(model_name)s", "%(app_label)s.change_%(model_name)s"],
        "PATCH": ["%(app_label)s.view_%(model_name)s", "%(app_label)s.change_%(model_name)s"],
        "DELETE": ["%(app_label)s.view_%(model_name)s", "%(app_label)s.delete_%(model_name)s"],
    }

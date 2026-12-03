from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .forms import LoginForm
from . import views

urlpatterns = [
    path("", views.WelcomeView.as_view(), name="welcome"),
    path("login/", LoginView.as_view(template_name="registration/login.html", authentication_form=LoginForm, redirect_authenticated_user=True), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("about/", views.AboutView.as_view(), name="about"),
    path("tasks/", views.TaskListView.as_view(), name="task_manager"),
    path("tasks/new/", views.TaskCreateView.as_view(), name="task_create"),
    path("tasks/<int:pk>/", views.TaskDetailView.as_view(), name="task_detail"),
    path("tasks/<int:pk>/edit/", views.TaskUpdateView.as_view(), name="task_edit"),
    path("tasks/<int:pk>/delete/", views.TaskDeleteView.as_view(), name="task_delete"),
]

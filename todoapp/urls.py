from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.task_list, name="task_list"),
    path('add/', views.task_add, name="task_add"),
    path('edit/<int:id>/', views.task_edit, name="task_edit"),
    path('delete/<int:id>/',views.task_delete, name="task_delete"),
    path('toggle/<int:id>/',views.task_toggle, name="task_toggle"),
    path('login/', auth_views.LoginView.as_view(template_name='todoapp/login.html'), name="login"),
    path('logout/', auth_views.LogoutView.as_view(), name="logout"),
    path('register/', views.register, name="register"),
]
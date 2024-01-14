from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name='index'),
    path("login/", views.login_process, name='login'),
    path("signup/", views.signup_process, name='signup'),
    path("logout/", views.logout_process, name='logout'),
]
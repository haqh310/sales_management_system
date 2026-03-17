from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import root_redirect

urlpatterns = [
    path('', root_redirect, name='root'),
    path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html", redirect_authenticated_user=True), name="login"),
    path("logout/", views.logout_view, name="logout"),
]
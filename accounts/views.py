from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm

def root_redirect(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')

# Create your views here.
def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():

        username = form.cleaned_data["username"]
        password = form.cleaned_data["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.role == "manager":
                return redirect("manager_dashboard")

            if user.role == "sale":
                return redirect("sale_dashboard")

    return render(request, "accounts/login.html", {"form": form})

@login_required
def logout_view(request):
    logout(request)
    return redirect("login")
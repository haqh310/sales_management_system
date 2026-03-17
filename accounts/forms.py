from django.contrib.auth.forms import AuthenticationForm
from django import forms
from .models import User    

class LoginForm(AuthenticationForm):
    TAILWIND_CSS = "w-full px-4 py-3 rounded-lg border border-slate-300 bg-slate-50 text-slate-900 placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition pr-4"
    username = forms.CharField(widget=forms.TextInput(attrs={'class': TAILWIND_CSS}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': TAILWIND_CSS}))

    class Meta:
        model = User
        fields = ['username', 'password']
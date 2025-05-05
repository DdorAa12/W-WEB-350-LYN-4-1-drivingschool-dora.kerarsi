from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from .models import User
from .form import RegisterForm , LoginForm
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect

User = get_user_model()
@csrf_protect

def index(request):
    return render(request , 'index.html')

def login(request):
    return render(request , 'login.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            print(f"New user registered: {form.cleaned_data}")
            if hasattr(user, 'is_secretary') and user.is_secretary:
                return render(request, 'secretary.html')
            return HttpResponse("Registration successful")
        else:
            print(f"failed : {form.errors}")
            return HttpResponse(f"Registration failed : {form.errors}")
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})
def login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                if hasattr(user, 'is_secretary') and user.is_secretary:
                    print(f"secretary")
                    return secretary(request)
                return HttpResponse("Login successful")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid form submission. Please correct the errors below.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

@login_required
def secretary(request):
    if hasattr(request.user, 'is_secretary') and request.user.is_secretary:
        return render(request, 'secretary.html')
    else:
        messages.error(request, "You do not have permission to access this page.")
        return HttpResponse("Access denied")

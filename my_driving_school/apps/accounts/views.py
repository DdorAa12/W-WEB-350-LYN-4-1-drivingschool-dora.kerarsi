from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.shortcuts import render, get_object_or_404, redirect
from .models import User
from .form import RegisterForm , LoginForm
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from django.shortcuts import redirect
from .models import Package
from .form import PackageForm

User = get_user_model()
@csrf_protect

def index(request):
    return render(request , 'index.html')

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
            messages.error(request, "Registration failed. Please correct the errors below.")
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
                    return redirect('accounts:secretary')
                return HttpResponse("Login successful")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid form submission. Please correct the errors below.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def logout(request):
    if request.user.is_authenticated:
        auth_logout(request)
        messages.success(request, "You have been logged out successfully.")
    else:
        messages.error(request, "You are not logged in.")
    return redirect('accounts:login')

@login_required
def secretary(request):
    if hasattr(request.user, 'is_secretary') and request.user.is_secretary:
        print(f"User {request.user.username} accessed the secretary page.")
        return render(request, 'secretary.html')
    else:
        messages.error(request, "You do not have permission to access this page.")
        print(f"Unauthorized access attempt by user {request.user.username}.")
        return HttpResponse("Access denied")


# Create
def package_create(request):
    if request.method == 'POST':
        form = PackageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('package_list')
    else:
        form = PackageForm()
    return render(request, 'package_form.html', {'form': form})

# Read (list)
def package_list(request):
    packages = Package.objects.all()
    return render(request, 'package_list.html', {'packages': packages})

# Update
def package_update(request, pk):
    package = get_object_or_404(Package, pk=pk)
    form = PackageForm(request.POST or None, instance=package)
    if form.is_valid():
        form.save()
        return redirect('package_list')
    return render(request, 'package_form.html', {'form': form})

# Delete
def package_delete(request, pk):
    package = get_object_or_404(Package, pk=pk)
    if request.method == 'POST':
        package.delete()
        return redirect('package_list')
    return render(request, 'package_confirm_delete.html', {'package': package})
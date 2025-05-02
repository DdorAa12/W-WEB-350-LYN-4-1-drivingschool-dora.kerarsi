from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from .form import RegisterForm


# Create your views here.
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
            form.save()
            return HttpResponse("Registration successful")
       else:
            print(f"failed : {form.cleaned_data}")
            
            return HttpResponse("Registration failed")
    else:
        form = RegisterForm()
    return render(request , 'register.html' , {'form': form})


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import *
from .forms import *
# Create your views here.
from django.contrib.auth import login, logout, authenticate



def all_users(request):
    users = CustomUser.objects.all()
    return render(request, 'users.html', {'users': users})


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            user = CustomUser.objects.filter(username == username)
            login(user)
            return redirect('users:all_users')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form':form})



def signin(request):
    if request.method == "POST":
        form = SignInForm(request.POST, request.FILES)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = CustomUser.objects.filter(username == username, password == password)
            if user.is_authenticate:
                login(user)
            return redirect('users:all_users')
    else:
        form = SignInForm()
    return render(request, 'signin.html', {'form':form})


def signout(request):
    pass
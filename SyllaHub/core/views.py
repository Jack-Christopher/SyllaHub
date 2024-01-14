from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .forms import CustomUserCreationForm
from django.contrib import messages


def index(request):
    return render(request, 'core/index.html')


def login_process(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, 'Login successful.')
            return redirect('index')
        
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'core/login.html')

                  
def signup_process(request):
    if request.method == 'POST':
        # form = UserCreationForm(request.POST)
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Signup successful. Please login.')
            return redirect('login')
        else: 
            messages.error(request, form.errors)
            return redirect('signup')
    else:
        form = UserCreationForm()

    return render(request, 'core/signup.html', {'form': form})


def logout_process(request):
    logout(request)
    messages.success(request, 'Logout successful.')
    return redirect('index')

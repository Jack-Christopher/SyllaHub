from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages


def index(request):
    return render(request, 'core/index.html')


def login_process(request):
    if request.method == 'POST':
        # Assuming your login form fields are 'username' and 'password'
        username = request.POST.get('username')
        password = request.POST.get('password')

        print("[DEBUG]", "username: ", username)
        print("[DEBUG]", "password: ", password)
        
        user = authenticate(request, username=username, password=password)
        print("[DEBUG]", "user: ", user)
        if user:
            login(request, user)
            messages.success(request, 'Login successful.')
            return redirect('index')
        
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'core/login.html')

                  
def signup_process(request):
    if request.method == 'POST':
        # Assuming your signup form fields are 'username', 'password1', and 'password2'
        form = UserCreationForm(request.POST)
        print("[DEBUG]", form.errors)
        
        if form.is_valid():
            print("[DEBUG]", "form is valid")
            user = form.save()
            login(request, user)
            messages.success(request, 'Signup successful. Please login.')
            return redirect('login')
        else: 
            print("[DEBUG]", "form is not valid due to: ", form.errors)
            messages.error(request, 'Unsuccessful signup due" to errors.')
            return redirect('signup')
    else:
        form = UserCreationForm()

    return render(request, 'core/signup.html', {'form': form})


def logout_process(request):
    logout(request)
    messages.success(request, 'Logout successful.')
    return redirect('index')

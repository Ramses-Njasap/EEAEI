from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser

def register_user(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')

        if not password or len(password) < 8:
            return render(request, 'accounts/register.html', {'error': 'Password must be at least 8 characters long'})

        try:
            user = CustomUser.objects.create_user(email=email, phone_number=phone_number, name=name, password=password)
            return redirect('login')
        except Exception as e:
            return render(request, 'accounts/register.html', {'error': str(e)})

    return render(request, 'accounts/register.html')


def login_user(request):
    if request.method == 'POST':
        identifier = request.POST.get('identifier')  # Can be email or phone
        password = request.POST.get('password')

        user = None
        if '@' in identifier:  # Email login
            user = authenticate(request, email=identifier, password=password)
        else:  # Phone number login
            user = CustomUser.objects.filter(phone_number=identifier).first()
            if user and user.check_password(password):
                login(request, user)

        if user:
            return redirect('home')
        return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})

    return render(request, 'accounts/login.html')


def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'home.html', {'user': request.user})


def logout_user(request):
    if request.method == 'POST':
        logout(request)
        return redirect('accounts:login')

from django.shortcuts import render, redirect
from .forms import AppointmentForm
from .models import Appointment
from django.contrib.auth.models import User
from django.contrib import messages


def home(request):
    return render(request, 'home.html')

def book_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            date = form.cleaned_data['date']
            Appointment.objects.create(
                name=name,
                email=email,
                date=date
            )

            return redirect('success')

    else:
        form = AppointmentForm()

    return render(request, 'book_appointment.html', {'form': form})

from django.shortcuts import render

def services(request):
    return render(request, 'services.html')

def contact(request):
    return render(request, 'contact.html')

def login(request):   
    return render(request, 'login.html')

def success(request):
    return render(request, 'success.html')

def book(request):
    return render(request, 'book.html')

def about(request):
    return render(request, 'about.html')

def register(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        if not username or not password:
            messages.error(request, "Username and password are required!")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "Account created successfully!")
            return redirect('login')

    return render(request, 'register.html')

def appointments(request):
    return render(request, 'book_appointment.html')






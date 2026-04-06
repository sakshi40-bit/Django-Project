from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login
from .models import Event
from .forms import EventForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth import login as auth_login
from django.contrib.auth.forms import UserCreationForm

def home(request):
    return render(request, 'home.html')

@login_required
def dashboard(request):
    events = Event.objects.all()   
    return render(request, 'dashboard.html', {'events': events})

def create(request):
    form = EventForm()         
    return render(request, 'create.html', {'form': form})

@login_required
def register(request):
    form = UserCreationForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        login(request, user)   # ✅ correct
        return redirect('dashboard')

    return render(request, 'register.html', {'form': form})

@login_required
def update_event(request, id):
    event = get_object_or_404(Event, id=id)
    form = EventForm(request.POST or None, instance=event)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'update_event.html', {'form': form})

@login_required
def delete_event(request, id):
    event = get_object_or_404(Event, id=id)
    event.delete()
    return redirect('dashboard')

def register(request):
    form = UserCreationForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        auth_login(request, user)   # ✅ fix
        return redirect('dashboard')

    return render(request, 'register.html', {'form': form})
def login(request):
    return redirect('dashboard')

@login_required
@login_required
def create_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)   # 👈 yaha
            event.user = request.user         # 👈 yaha
            event.save()                      # 👈 yaha
            return redirect('dashboard')
    else:
        form = EventForm()

    return render(request, 'create.html', {'form': form})

def update_event(request, id):
    pass

def delete_event(request, id):
    pass
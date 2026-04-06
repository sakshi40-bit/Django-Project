from django.shortcuts import render, redirect
from .models import Expense
from django.db.models.functions import ExtractMonth
from django.db.models import Sum


def home(request):
    return render(request, 'index.html')


def dashboard(request):
    return render(request, 'dashboard.html')


def add_expense(request):
    if request.method == 'POST':
        Expense.objects.create(
            amount=request.POST['amount'],
            category=request.POST['category'],
            date=request.POST['date']
        )
        return redirect('view_expense')
    return render(request, 'add_expense.html')


def view_expense(request):
    data = Expense.objects.all()
    return render(request, 'view_expense.html', {'data': data})


def edit_expense(request, id):
    exp = Expense.objects.get(id=id)
    if request.method == 'POST':
        exp.amount = request.POST['amount']
        exp.category = request.pn['category']
        exp.date = request.POST['date']
        exp.save()
        return redirect('view_expense')
    return render(request, 'edit_expense.html', {'exp': exp})

def delete_expense(request, id):
    exp = Expense.objects.get(id=id)
    exp.delete()
    return redirect('view_expense')

def monthly(request):
    month = request.GET.get('month')

    data = Expense.objects.all()

    if month:
        data = data.annotate(m=ExtractMonth('date')).filter(m=month)

    total = data.aggregate(Sum('amount'))['amount__sum']

    return render(request, 'monthly.html', {'data': data, 'total': total})

def yearly(request):
    total = Expense.objects.aggregate(Sum('amount'))['amount__sum']
    return render(request, 'yearly.html', {'total': total})

def filter_category(request):
    cat = request.GET.get('category')
    data = Expense.objects.filter(category=cat)
    return render(request, 'filter_category.html', {'data': data})


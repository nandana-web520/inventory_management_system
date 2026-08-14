from django.shortcuts import render, redirect
from . models import product, category
from .forms import ProductForm, CategoryForm

def home(request):
    return render(request,'home.html')
def dashboard(request):
    return render(request,'dashboard.html')

def category_list(request):
    categories = category.objects.all()
    return render(request,'category_list.html',{'categories': categories})

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'category_form.html', {'form': form})

def product_list(request):
    products = product.objects.all()
    return render(request,'product_list.html',{'products': products})

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product_form.html', {'form': form})
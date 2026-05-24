from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Product
from django.contrib.auth.decorators import login_required
from .forms import ProductForm
from django.db.models import Q 
from .models import Order

def home_view(request):
    query = request.GET.get('q')
    products = Product.objects.filter(is_sold = False)
    if query:
        # Search in product name OR description. 'icontains' is case-insensitive.
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    context = {
        'products' : products
    }
    return render(request, 'core/home.html', context)

def product_detail_view(request, pk):
    product = Product.objects.get(id=pk)
    context = {
        'product': product
    }
    return render(request, 'core/product_detail.html', context)

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'core/signup.html', {'form':form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required 
def product_create_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            return redirect('product_detail', pk=product.id)
    else:
        form = ProductForm()
    return render(request, 'core/product_form.html', {'form': form})

@login_required
def product_update_view(request, pk):
    product = Product.objects.get(id = pk)
    if product.seller != request.user:
        return redirect('home')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_detail', pk = product.id)
    else:
        form = ProductForm(instance=product)
    return render(request, 'core/product_form.html', {'form':form})

@login_required #what is decorator what does it do ?
def product_delete_view(request, pk):
    product = Product.objects.get(id = pk)
    if product.seller != request.user:
        return redirect('home')
    if request.method == 'POST':
        product.delete()
        return redirect('home')
    return render(request, 'core/product_confirm_delete.html', {'product': product})


@login_required
def buy_now_view(request, pk):
    product = Product.objects.get(id=pk)
    if product.seller != request.user and not product.is_sold:
        # Create an order
        Order.objects.create(buyer=request.user, product=product)
        # Mark the product as sold
        product.is_sold = True
        product.save()
    return redirect('product_detail', pk=pk)
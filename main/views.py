from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import TemplateView
from django.contrib.auth import logout
from .models import Product
from .forms import RegistrationForm
from .utils import add_to_cart, get_cart, remove_from_cart, update_qty, totals
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


# ----------------------------
# Home Page
# ----------------------------
class HomeView(TemplateView):
    template_name = "home.html"


# ----------------------------
# Products
# ----------------------------
def product_list(request):
    q = request.GET.get("q", "").strip()
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, "shop.html", {"products": products, "q": q})

def product_list1(request):
    q = request.GET.get("q", "").strip()
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, "files.html", {"products": products, "q": q})

def product_list2(request):
    q = request.GET.get("q", "").strip()
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, "paper.html", {"products": products, "q": q})

def product_list3(request):
    q = request.GET.get("q", "").strip()
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, "pen.html", {"products": products, "q": q})

def product_list4(request):
    q = request.GET.get("q", "").strip()
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, "school.html", {"products": products, "q": q})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "product_detail.html", {"product": product})


# ----------------------------
# Cart
# ----------------------------
def add_to_cart_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    add_to_cart(request, product, qty=int(request.POST.get("qty", 1)))
    messages.success(request, f"Added {product.name} to cart")
    return redirect("cart")


def cart_view(request):
    cart = get_cart(request)
    subtotal, tax, total = totals(cart)
    return render(
        request,
        "cart.html",
        {
            "cart": cart,
            "subtotal": subtotal,
            "tax": tax,
            "total": total,
        },
    )


def update_cart_view(request, pk):
    update_qty(request, pk, request.POST.get("qty", 1))
    return redirect("cart")


def remove_from_cart_view(request, pk):
    remove_from_cart(request, pk)
    messages.info(request, "Item removed.")
    return redirect("cart")


# Register View
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("register")

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Registration successful! Please log in.")
        return redirect("login")

    return render(request, "registration/register.html")  # Fixed path

# Login View
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {user.username}!")
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "registration/login.html")  # Fixed path

 # Logout View 
def logout_view(request):     
    logout(request)     
    messages.success(request, "You have been logged out.")     
    return redirect("login") 

# ----------------------------
# Static Pages
# ----------------------------
class AboutView(TemplateView):
    template_name = "about.html"


class ContactView(TemplateView):
    template_name = "contact.html"


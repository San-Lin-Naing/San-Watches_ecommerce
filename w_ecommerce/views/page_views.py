from django.shortcuts import render, redirect, get_object_or_404
from apps.products.models import ProductModel
from apps.categories.models import CategoryModel
from apps.cart.models import CartModel

from django.db.models import Q
from django.core.paginator import Paginator

from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from django.core.mail import send_mail
from django.conf import settings
import string
import secrets


def index(request):
    return render(request, "index.html")


def shop(request):
    products = ProductModel.objects.all().order_by("-created_at")
    categories = CategoryModel.objects.all()

    category_id = request.GET.get("category", '')
    search = request.GET.get("search", "").strip()

    if search: 
        products = products.filter(
            Q(title__icontains=search)|
            Q(description__icontains=search)|           
            Q(category__name__icontains=search)|
            Q(price__icontains=search)
        )

    if category_id:
        products = products.filter(category_id=category_id)

    paginator = Paginator(products, 6)
    page_number = request.GET.get("page")
    product_page = paginator.get_page(page_number)

    context = {
        "products" : product_page,
        "categories": categories,
        "selected_category": category_id,
        "search" : search,
    }
    return render(request, "shop.html", context)

def user_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        useremail = request.POST.get("useremail")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")    

        if password != confirm_password:
            messages.error(request, "Password doesn't match")
            return redirect("register")

        if User.objects.filter(username = username).exists():
            messages.error(request, "User already exist!")
            return redirect("register")
        else:
            alphabet = string.ascii_uppercase + string.digits
            otp = ''.join(secrets.choice(alphabet) for i in range(6))

            request.session['reg_data']={
                'username': username,
                'email': useremail,
                'password': password,
                'otp': otp,
            }

            send_mail (
                "Your verification code",
                f"Your OTP is {otp}",
                settings.DEFAULT_FROM_EMAIL,
                recipient_list=[useremail],
                fail_silently=False,
            )
            messages.info(request, "Verification code send successfully. ")
            return redirect("verify_otp")
        
        # User.objects.create_user(
        #     username = username,
        #     email = useremail,
        #     password = password,
        # )
        # messages.success(request, "Register successfully")
        # return redirect("login")
    
    return render(request, "register.html")

def verify_otp(request):
    if "reg_data" not in request.session:
        return redirect("register")

    if request.method == "POST":
        user_otp = request.POST.get("otp")
        reg_data = request.session.get('reg_data')

        if user_otp == reg_data['otp']:
            user = User.objects.create_user(
                username=reg_data['username'],
                email=reg_data['email'],
                password=reg_data['password'],
            )
            del request.session['reg_data']
            messages.success(request, "Register successfully.")
            return redirect("login")
        else:
            messages.error(request, "Invalid OTP code.")

    return render(request, "verify_otp.html")

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successfully.")
            return redirect("index")
        else:
            messages.error(request, "Invalid username or password.")
            return redirect("login")
    return render(request, "login.html")

def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully..')
    return redirect('index')

def cart_list(request):
    cart, created = CartModel.objects.get_or_create(user = request.user)

    products =  cart.products.all()

    total_price = sum(i.price for i in products)

    context = {
        "products_data" : products,
        "total_price" : total_price,
    }
    return render(request, "cart.html", context)

def add_to_cart(request, pk):
    product = get_object_or_404(ProductModel, id=pk)

    cart, created = CartModel.objects.get_or_create(user=request.user)

    cart.products.add(product)
    messages.success(request, "Cart add successfully.")
    
    return redirect('cart')

def remove_from_cart(request, pk):
    product = get_object_or_404(ProductModel, id=pk)

    cart, created = CartModel.objects.get_or_create(user = request.user)

    cart.products.remove(product)
    messages.success(request, "Cart remove successfully.")

    return redirect("cart")
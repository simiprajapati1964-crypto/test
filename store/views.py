from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

from .models import Product, Cart, CartItem, Profile, UploadedImage
from .forms import UserRegisterForm, UserLoginForm, ContactForm, ProfileForm


# =========================
# GALLERY
# =========================

from django.shortcuts import render

def home(request):
    return render(request, 'store/home.html') 

def store_views(request):
    images = UploadedImage.objects.all()
    return render(request, 'gallery.html', {'images': images})


# =========================
# HOME
# =========================
def index(request):
    products = Product.objects.all()[:8]
    return render(request, 'store/index.html', {'products': products})


# =========================
# PRODUCTS
# =========================
def products(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})


# =========================
# PRODUCT DETAIL
# =========================
def product_detail(request, pk):
    product = get_object_or_404(Product, id=pk)
    return render(request, 'product-details.html', {'product': product})


# =========================
# REGISTER
# =========================
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import UseregisterForm

def register_view(request):
    if request.method == "POST":
        form = UseregisterForm(request.POST)

        if form.is_valid():
            full_name = form.cleaned_data['full_name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            confirm_password = form.cleaned_data['confirm_password']

            if password != confirm_password:
                return render(request, "register.html", {
                    "form": form,
                    "error": "Passwords do not match"
                })

            if User.objects.filter(username=full_name).exists():
                return render(request, "register.html", {
                    "form": form,
                    "error": "User already exists"
                })

            User.objects.create_user(
                username=full_name,
                email=email,
                password=password
            )

            return redirect("thank_you")

    else:
        form = UseregisterForm()

    return render(request, "register.html", {"form": form})


def thank_you(request):
    return render(request, "thank_you.html")


# =========================
# LOGIN
# =========================
def login_view(request):
    form = UserLoginForm(request.POST or None)

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('index')

    return render(request, 'login.html', {'form': form})


# =========================
# LOGOUT
# =========================
def logout_view(request):
    logout(request)
    return redirect('index')


# =========================
# PROFILE
# =========================
def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    profile, created = Profile.objects.get_or_create(user=request.user)

    form = ProfileForm(request.POST or None, instance=profile)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('profile')

    return render(request, 'profile.html', {'form': form})


# =========================
# ADD TO CART
# =========================
def add_to_cart(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    product = get_object_or_404(Product, id=pk)

    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    cart_item.quantity += 1
    cart_item.save()

    return redirect('cart')


# =========================
# CART
# =========================
def cart_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.cartitem_set.all()

    total = sum(item.product.price * item.quantity for item in items)

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


# =========================
# REMOVE CART ITEM
# =========================
def remove_from_cart(request, pk):
    item = get_object_or_404(CartItem, id=pk)
    item.delete()
    return redirect('cart')


# =========================
# CONTACT
# =========================
def contact_view(request):
    form = ContactForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('contact')

    return render(request, 'contact.html', {'form': form})


# =========================
# ABOUT
# =========================
def about_view(request):
    return render(request, 'about.html')
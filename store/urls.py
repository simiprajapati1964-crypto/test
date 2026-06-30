from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('products/', views.products, name='products'),
    path('cart/', views.cart_view, name='cart'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='profile'),
    path('contact/', views.contact_view, name='contact'),
    path('gallery/', views.store_views, name='gallery'),
    path('about/', views.about_view, name='about'),
    path('register/', views.register_view, name='register'),
    path('', views.home, name='home')

]
"""
URL configuration for w_ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from views import page_views, category_views, product_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', page_views.index, name="index"),
    path('shop/', page_views.shop, name="shop"),
    path('category/', category_views.category_list, name="category_list"),
    path('category_create/', category_views.category_create, name="category_create"),
    path('category_update/<int:pk>/', category_views.category_update, name="category_update"),
    path('category_delete/<int:pk>/', category_views.category_delete, name="category_delete"),
    path('product_list/', product_views.product_list, name="product_list"),
    path('product_create/', product_views.product_create, name="product_create"),
    path('product_update/<int:pk>/', product_views.product_update, name="product_update"),
    path('product_delete/<int:pk>', product_views.product_delete, name="product_delete"),
    path('register/', page_views.user_register, name="register"),
    path('login/', page_views.user_login, name="login"),
    path('logout/', page_views.user_logout, name="logout"),
    path('verify_otp', page_views.verify_otp, name="verify_otp"),

    path('cart/', page_views.cart_list, name="cart"),
    path('add_to_cart/<int:pk>/', page_views.add_to_cart, name="add_to_cart"),
    path('remove_form_cart/<int:pk>', page_views.remove_from_cart, name="remove_from_cart"),

    path('', include('pwa.urls'))

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

from django.contrib import admin

# Register your models here.
from apps.products.models import ProductModel

admin.site.register(ProductModel)

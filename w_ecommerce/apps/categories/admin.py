from django.contrib import admin

# Register your models here.
from apps.categories.models import CategoryModel


admin.site.register(CategoryModel)
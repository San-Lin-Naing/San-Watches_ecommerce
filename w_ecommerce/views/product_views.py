from django.shortcuts import render,redirect, get_object_or_404
from apps.products.models import ProductModel
from apps.categories.models import CategoryModel
from django.contrib import messages
from django.contrib.auth.decorators import login_required ,permission_required
from django.db.models import Q

@login_required
@permission_required("product.view_product_list", raise_exception=True)
def product_list(request):

    search = request.GET.get("search", "").strip()

    products = ProductModel.objects.all().order_by("-created_at")

    if search:
        products = products.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search) |
            Q(price__icontains=search) |
            Q(category__name__icontains=search)
        )

    context = {
        "products": products,
        "search": search,
    }

    return render(request, "product_list.html", context)

def product_create(request):
    categories = CategoryModel.objects.all()
    if request.method == "POST":
      product = ProductModel.objects.create(
         title = request.POST.get("title"),
         price = request.POST.get("price"),
         qty = request.POST.get("qty"),
         image = request.FILES.get("image"),
         category_id = request.POST.get("category"),
         description = request.POST.get("description")
      )
      product.save()
      messages.success(request, "Product create successfully!")
      return redirect("product_list")
    context ={
        "categories":categories,
    }
    return render(request, "product_create.html",context)

def product_update(request, pk):
   product = get_object_or_404(ProductModel, id=pk)
   categories = CategoryModel.objects.all()
   if request.method == "POST":
        product.title = request.POST.get("title")
        product.price = request.POST.get("price")
        product.qty = request.POST.get("qty")
        product.description = request.POST.get("description")

        if request.FILES.get('image'):
            product.image.delete(save=False)
            product.image = request.FILES.get("image")
        product.category_id = request.POST.get("category")
        product.save()
        messages.success(request, "Product Update successfully")
        return redirect("product_list")

   context ={
       "product": product,
       "categories": categories
   }
   return render(request, "product_update.html",context)

def product_delete(request, pk):
    product = get_object_or_404(ProductModel, id=pk)
    if product.image:
        product.image.delete(save=False)
    product.delete()
    messages.error(request, "Product delete successfully.")
    return redirect("product_list")
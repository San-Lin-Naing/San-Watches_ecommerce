from django.shortcuts import render, redirect
from apps.categories.models import CategoryModel
from django.contrib import messages
from django.contrib.auth.decorators import login_required ,permission_required

@login_required
@permission_required("categories.view_category_list", raise_exception=True)
def category_list(request):
    categories = CategoryModel.objects.all().order_by("-created_at")
    context = {
        "cat" : categories,
    }
    return render(request, "category_list.html", context)


@login_required
@permission_required("categories.add_category_list", raise_exception=True)
def category_create(request):
    if request.method == "POST":
        category = CategoryModel.objects.create(
            name = request.POST.get("name")
        )
        category.save()
        messages.success(request, "category create successfully!")
        return redirect("category_list")
    return render(request, "category_create.html")

@login_required
@permission_required("categories.change_category_list", raise_exception=True)
def category_update(request, pk):
    category = CategoryModel.objects.get(id=pk)
    if request.method == "POST":
        category.name = request.POST.get("name")
        category.save()
        messages.success(request, "category Update successfully")
        return redirect("category_list")

    context = {
        "category":category
    }
    return render(request, "category_update.html", context)

@login_required
@permission_required("categories.delete_category_list", raise_exception=True)
def category_delete(request, pk):
    category = CategoryModel.objects.get(id=pk)
    category.delete()
    messages.error(request, "category delete successfully.")
    return redirect("category_list")
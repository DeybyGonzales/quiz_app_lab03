from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Category
from .forms import CategoryForm

def category_list(request):
    categories = Category.objects.all()
    return render(request, "categories/category_list.html", {"categories": categories})

def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    exams = category.exams.all()
    return render(request, "categories/category_detail.html", {"category": category, "exams": exams})

def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category created successfully!")
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, "categories/category_form.html", {"form": form})

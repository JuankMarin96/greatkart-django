from django.shortcuts import render, get_object_or_404

from category.models import Category
from store.models import Product


# Create your views here.
def store(request, category_slug=None):
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = Product.objects.filter(category=category)
    else:
        products = Product.objects.all()

    products_count = products.count()
    context = {
        'products': products,
        'products_count': products_count,
    }
    return render(request, 'store/store.html', context)

def product_detail(request,category_slug,product_slug):
    product_single = get_object_or_404(Product, category__slug=category_slug, slug=product_slug)
    context = {
        'product_single': product_single,
    }
    return render(request,'store/product_detail.html', context)
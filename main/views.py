from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Product


def product_list(request):
    if request.method == 'POST':
        Product.objects.all().delete()

    products = Product.objects.all().order_by('id')
    page = request.GET.get('page', 1)
    paginator = Paginator(products, 16)
    paginated_products = paginator.get_page(page)

    return render(request, 'products_list.html', {'products': paginated_products})


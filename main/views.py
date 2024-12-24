from django.core.paginator import Paginator
from django.shortcuts import render

from .crawlers import crawl_divar, crawl_tagmond
from .models import Product


def product_list(request):
    if request.method == 'POST':
        Product.objects.all().delete()
        crawl_divar()
        crawl_tagmond()

    products = Product.objects.all().order_by('id')
    page = request.GET.get('page', 1)
    paginator = Paginator(products, 16)
    paginated_products = paginator.get_page(page)

    return render(request, 'products_list.html', {'products': paginated_products})


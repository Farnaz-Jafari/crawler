from django.urls import path

from main.views import product_list

urlpatterns = [
    path('', product_list, name='products_list'),
]

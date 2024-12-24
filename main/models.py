from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=150, default="نام محصول نامشخص")
    price = models.CharField(max_length=50, default="قیمت نامشخص")
    image_url = models.URLField(default='/static/default-product.png')

    def __str__(self):
        return self.name

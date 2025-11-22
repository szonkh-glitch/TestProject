from itertools import product

from django_filters import FilterSet
from .models import Product

class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'product_type': ['exact'],
            'product_price': ['gt', 'lt'],
        }
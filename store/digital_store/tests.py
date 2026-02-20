from django.test import TestCase

# Create your tests here.

# Функция фильтрации товаров по запросам из парметров
def filter_products(request, products):
    brand = request.GET.get('brand')
    discount_to = request.GET.get('discount_to')
    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')


    if brand:
        products = products.filter(brand__slug=brand)
    if discount_to:
        products = products.filter(discount__lte=discount_to).exclude(discount=0)
    if price_from:
        products = products.filter(price__gte=price_from)
    if price_to:
        products = products.filter(price__lte=price_to)

    return products
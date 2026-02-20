from django import template
from digital_store.models import Category, FavoriteProduct

register = template.Library()

@register.simple_tag()
def get_categories():
    categories = Category.objects.all()
    return categories

@register.simple_tag(takes_context=True)
def query_params(context, **kwargs):
    query = context['request'].GET.copy()
    for key, value in kwargs.items():
        if value is not None and (key != 'page' or value != 1):
            query[key] = value
        elif key in query:
            del query[key]

    return query.urlencode()




@register.simple_tag()
def get_favorites(user):
    favorites = FavoriteProduct.objects.filter(user=user)
    products = [i.product for i in favorites]
    return products

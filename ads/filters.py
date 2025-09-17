from django_filters import rest_framework as filters
from .models import Ad
class AdFilter(filters.FilterSet):
    price_min = filters.NumberFilter(field_name='price', lookup_expr='gte')
    price_max = filters.NumberFilter(field_name='price', lookup_expr='lte')
    category = filters.NumberFilter(field_name='category__id', lookup_expr='exact')
    author = filters.CharFilter(field_name='author__username', lookup_expr='iexact')
    title = filters.CharFilter(field_name='title', lookup_expr='icontains')
    class Meta:
        model = Ad
        fields = ['price_min','price_max','category','author','title']

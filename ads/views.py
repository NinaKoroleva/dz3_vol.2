from rest_framework import viewsets, permissions, filters as drf_filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Ad
from .serializers import AdSerializer
from .permissions import IsAuthorOrReadOnly
from .filters import AdFilter
class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.all().select_related('author','category')
    serializer_class = AdSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly)

    filter_backends = (DjangoFilterBackend, drf_filters.SearchFilter, drf_filters.OrderingFilter)
    filterset_class = AdFilter
    search_fields = ('title','description')
    ordering_fields = ('price','created_at','title')
    ordering = ('-created_at',)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

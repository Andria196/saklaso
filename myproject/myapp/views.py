from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle
from django_filters.rest_framework import DjangoFilterBackend
from .models import Author, Category, Post
from .serializers import AuthorSerializer, CategorySerializer, PostSerializer


class PostPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 20



class CustomAnonThrottle(AnonRateThrottle):
    rate = '2/min'

class CustomUserThrottle(UserRateThrottle):
    rate = '10/min'

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    throttle_classes = [CustomUserThrottle, CustomAnonThrottle]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'email', 'bio']
    ordering_fields = ['name']

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    throttle_classes = [CustomUserThrottle, CustomAnonThrottle]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name']

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    pagination_class = PostPagination
    throttle_classes = [CustomUserThrottle, CustomAnonThrottle]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['author__name', 'category__name', 'published_at']
    search_fields = ['title', 'content', 'author__name', 'category__name']
    ordering_fields = ['published_at', 'title']
    ordering = ['-published_at']
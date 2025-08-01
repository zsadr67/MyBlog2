from django_filters.rest_framework import DjangoFilterBackend

from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from blog.models import Post
from blog.serializer import PostSerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    filter_backends = [SearchFilter , DjangoFilterBackend]  # استفاده از فیلتر جستجو
    search_fields = ('title', 'content') # جستجوی عمومی
    filterset_fields = ('title', 'content') # فیلتر دقیق بر اساس فیلدها

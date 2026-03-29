from rest_framework import routers
from .views import AuthorViewSet, CategoryViewSet, PostViewSet

router = routers.DefaultRouter()
router.register(r'authors', AuthorViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'posts', PostViewSet)

urlpatterns = router.urls
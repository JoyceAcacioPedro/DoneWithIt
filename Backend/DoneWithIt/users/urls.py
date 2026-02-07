from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileViewSet, UserRegistrationView

router = DefaultRouter()
router.register(r'profile', ProfileViewSet, basename='profile')

urlpatterns = [
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('', include(router.urls)),
]
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, CategoryViewSet

# 1. Criamos o roteador
router = DefaultRouter()

# 2. Registramos as rotas
# O primeiro argumento é o prefixo da URL (ex: /items/)
# O segundo é a View que controla essa URL
router.register(r'items', ProductViewSet)
router.register(r'categories', CategoryViewSet)

# 3. Incluímos as rotas geradas na lista oficial do app
urlpatterns = [
    path('', include(router.urls)),
]
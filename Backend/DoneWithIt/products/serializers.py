from rest_framework import serializers

from rest_framework import serializers
from .models import Product, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']

class ProductSerializer(serializers.ModelSerializer):
    # Campos que buscam informações de modelos relacionados (User e Category)
    seller_name = serializers.ReadOnlyField(source='seller.username')
    category_display = CategorySerializer(source='category', read_only=True)
    
    # Campo para mostrar o texto amigável do status (ex: "Second Hand" em vez de "2ND")
    condition_display = serializers.CharField(source='get_condition_display', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'seller', 'seller_name', 'category', 'category_display', 
            'title', 'description', 'price', 'condition', 'condition_display',
            'image', 'is_sold', 'created_at'
        ]
        # O seller não deve ser enviado pelo React, o Django pegará do usuário logado
        read_only_fields = ['seller', 'is_sold']
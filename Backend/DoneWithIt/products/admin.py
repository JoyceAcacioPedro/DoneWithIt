from django.contrib import admin
from .models import Category, Product
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    # Preenche o slug automaticamente enquanto você digita o nome
    prepopulated_fields = {'slug': ('name',)}

# Configuração para os Produtos
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Colunas que aparecerão na lista do painel
    list_display = ['title', 'seller', 'price', 'condition', 'is_sold', 'created_at']
    # Filtros na lateral direita
    list_filter = ['is_sold', 'condition', 'category', 'created_at']
    # Campos que permitem busca
    search_fields = ['title', 'description']
    # Permite editar o preço e o status de vendido direto na lista
    list_editable = ['price', 'is_sold']
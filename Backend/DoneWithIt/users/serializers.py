from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Profile

class ProfileSerializer(serializers.ModelSerializer):
    # Puxamos o username do modelo User relacionado
    username = serializers.ReadOnlyField(source='user.username')
    email = serializers.ReadOnlyField(source='user.email')

    class Meta:
        model = Profile
        fields = ['id', 'username', 'email', 'phone', 'avatar', 'bio', 'location']

class UserRegistrationSerializer(serializers.ModelSerializer):
    # Criamos um serializer específico para o cadastro (Signup)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
  
    def create(self, validated_data):
        # Método para criptografar a senha antes de salvar no banco
        user = User.objects.create_user(**validated_data)
        # Cria automaticamente um perfil vazio para o novo usuário
        Profile.objects.create(user=user)
        return user
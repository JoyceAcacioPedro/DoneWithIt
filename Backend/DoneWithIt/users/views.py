from django.shortcuts import render

from rest_framework import viewsets, generics, permissions
from django.contrib.auth.models import User
from .models import Profile
from .serializers import ProfileSerializer, UserRegistrationSerializer

class UserRegistrationView(generics.CreateAPIView):
    """
    View apenas para criar novos usuários (Signup).
    """
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny] # Qualquer um pode se cadastrar

class ProfileViewSet(viewsets.ModelViewSet):
    """
    View para visualizar e editar o perfil do usuário.
    """
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated] # Precisa estar logado

    def get_queryset(self):
        # Regra de Ouro: O usuário só vê o SEU próprio perfil.
        return Profile.objects.filter(user=self.request.user)

    def perform_update(self, serializer):
        # Garante que ao atualizar, o dono continue sendo ele mesmo
        serializer.save(user=self.request.user)

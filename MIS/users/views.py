from rest_framework.permissions import AllowAny
from rest_framework import generics

from .serializers import UserRegistrationSerializer
from .models import UserModel


class UserRegistrationView(generics.CreateAPIView):
    queryset = UserModel.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny, ]

from rest_framework import generics
from .models import Profile
from .serializers import ProfileSerializer


class ProfileListCreateView(generics.ListCreateAPIView):
    """GET — список профилей, POST — создать профиль."""
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer


class ProfileDetailView(generics.RetrieveUpdateDestroyAPIView):
    """GET / PUT / PATCH / DELETE для конкретного профиля."""
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

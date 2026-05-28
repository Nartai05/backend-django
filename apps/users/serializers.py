from rest_framework import serializers
from .models import Profile


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'username', 'full_name', 'email', 'role', 'bio', 'created_at']
        read_only_fields = ['id', 'created_at']

from rest_framework import serializers
from rest_framework.serializers import ModelSerializer, ReadOnlyField
from .models import *


class NoteSerializer(ModelSerializer):
    username = ReadOnlyField(source='user.username')

    class Meta:
        model = Note
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at']


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    phone = serializers.CharField()
    password = serializers.CharField()
    password2 = serializers.CharField()


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()
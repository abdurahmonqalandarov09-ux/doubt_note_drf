from datetime import datetime
from decimal import Decimal, InvalidOperation
from django.contrib.auth import authenticate
from django.db.models import Q
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken

from .models import *
# from .permissions import *
from .serializers import *




def check_notes(notes):
    today = timezone.now().date()
    for note in notes:
        if note.status == 'waiting' and note.end_date < today:
            note.status = 'unreturned'
            note.save()





class RegisterationAPIView(APIView):
    serializer_class = RegisterSerializer

    def post(self, request):
        username = request.data.get('username')
        phone = request.data.get('phone')
        password = request.data.get('password')
        password2 = request.data.get('password2')

        if not username or not phone or not password:
            return Response({'error': 'Fill all the fields'}, status=status.HTTP_400_BAD_REQUEST)
        if password != password2:
            return Response({'error': 'Password is unmatching'}, status=status.HTTP_400_BAD_REQUEST)
        if CustomUser.objects.filter(phone=phone).exists():
            return Response({'error': 'This phone already taken'}, status=status.HTTP_400_BAD_REQUEST)
        if CustomUser.objects.filter(username=username).exists():
            return Response({'error': 'This username already taken'}, status=status.HTTP_400_BAD_REQUEST)

        user = CustomUser.objects.create_user(username=username, phone=phone, password=password)
        return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)


class LoginAPIView(APIView):
    serializer_class = LoginSerializer

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'error': 'Fill all the fields'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            }, status=status.HTTP_200_OK)
        return Response({'error': 'Invalid username or password'}, status=status.HTTP_401_UNAUTHORIZED)


class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = LogoutSerializer

    def post(self, request):
        refresh = request.data.get('refresh')
        if not refresh:
            return Response({'error': 'Refresh token is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh)
            token.blacklist()
        except TokenError:
            return Response({'error': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'User logout successfully'}, status=status.HTTP_200_OK)





class CreateReadNoteAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        notes = Note.objects.filter(user=request.user)
        check_notes(notes)
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class UpdateDeleteNoteAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def put(self, request, id):
        note = Note.objects.filter(id=id, user=request.user)
        if not note:
                    return Response({'error': 'Note not found'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = NoteSerializer(note, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer._errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        note = Note.objects.filter(id=id, user=request.user)
        if not note:
            return Response({'error': 'Note not found'}, status=status.HTTP_400_BAD_REQUEST)
        note.delete()
        return Response({'message': 'Note deleted successfully'}, status=status.HTTP_200_OK)
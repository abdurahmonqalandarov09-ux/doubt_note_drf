from django.urls import path
from .views import *

from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import *

urlpatterns = [
    path('registration/', RegisterationAPIView.as_view(), name='reg'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('notes/', CreateReadNoteAPIView.as_view(), name='notes'),
    path('notes/<int:id>/', UpdateDeleteNoteAPIView.as_view(), name='note_update_delete'),
]
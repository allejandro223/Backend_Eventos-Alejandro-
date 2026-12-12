from django.urls import path
from .views import CategoriaList, EventoDetalle

urlpatterns = [
    path('categorias/', CategoriaList.as_view()),
    path('eventos/<int:pk>/', EventoDetalle.as_view()),
]
from .views import RegistroView, PerfilView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns += [
    path('auth/register/', RegistroView.as_view()),
    path('auth/token/', TokenObtainPairView.as_view()),
    path('auth/token/refresh/', TokenRefreshView.as_view()),
    path('auth/profile/', PerfilView.as_view()),
]

from .views import EventoList

urlpatterns += [
    path('eventos/', EventoList.as_view()),
]
from .views import CategoriaDetalle, EtiquetaList

urlpatterns += [
    path('categorias/<int:pk>/', CategoriaDetalle.as_view()),
    path('etiquetas/', EtiquetaList.as_view()),
]
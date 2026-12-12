from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, BasePermission, SAFE_METHODS
from rest_framework.renderers import JSONRenderer
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Categoria, Evento
from .serializers import CategoriaSerializer, EventoSerializer


class CategoriaList(generics.ListCreateAPIView):
    queryset = Categoria.objects.all().order_by('nombre')
    serializer_class = CategoriaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    authentication_classes = [JWTAuthentication]
    renderer_classes = [JSONRenderer]
    pagination_class = None


class EsOrganizador(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.method in SAFE_METHODS or obj.organizador_id == request.user.id


class EventoDetalle(generics.RetrieveUpdateDestroyAPIView):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, EsOrganizador]
    authentication_classes = [JWTAuthentication]
    renderer_classes = [JSONRenderer]

    def perform_update(self, serializer):
        serializer.save(organizador=self.request.user)

from rest_framework import generics, permissions
from rest_framework_simplejwt.authentication import JWTAuthentication
from .serializers import RegistroSerializer, UsuarioSerializer


class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]
    authentication_classes = []


class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

from rest_framework.pagination import PageNumberPagination
from .models import Evento

class EventoPagination(PageNumberPagination):
    page_size = 6
    page_size_query_param = 'page_size'
    max_page_size = 50


class EventoList(generics.ListCreateAPIView):
    queryset = Evento.objects.all().order_by('titulo')
    serializer_class = EventoSerializer
    pagination_class = EventoPagination
    permission_classes = [IsAuthenticatedOrReadOnly]
    authentication_classes = [JWTAuthentication]
    def get_queryset(self):
        from django.db.models import Q

        queryset = super().get_queryset()
        params = self.request.query_params

        search = params.get('search', '').strip()

        if search:
            queryset = queryset.filter(
                Q(titulo__icontains=search) |
                Q(descripcion__icontains=search) |
                Q(lugar__icontains=search)
            )

        categoria = params.get('categoria')

        if categoria:
            try:
                queryset = queryset.filter(
                    categoria_id=int(categoria)
                )
            except ValueError:
                pass

        if params.get('mios') == '1':
            if self.request.user.is_authenticated:
                queryset = queryset.filter(
                    organizador=self.request.user
                )

        ordering = params.get('ordering', 'titulo')

        if ordering not in [
            'titulo', '-titulo', 'id', '-id'
        ]:
            ordering = 'titulo'

        return queryset.order_by(ordering)

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)

from .models import Categoria, Etiqueta
from .serializers import CategoriaSerializer, EtiquetaSerializer


class CategoriaDetalle(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    authentication_classes = [JWTAuthentication]
    renderer_classes = [JSONRenderer]

    def destroy(self, request, *args, **kwargs):
        from django.db.models.deletion import ProtectedError
        from rest_framework.response import Response

        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {'detail': 'La categoria tiene eventos asociados.'},
                status=409
            )


class EtiquetaList(generics.ListCreateAPIView):
    queryset = Etiqueta.objects.all().order_by('nombre')
    serializer_class = EtiquetaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    authentication_classes = [JWTAuthentication]
    renderer_classes = [JSONRenderer]
    pagination_class = None
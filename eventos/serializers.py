from rest_framework import serializers
from .models import Categoria, Etiqueta, Evento


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = ['id', 'nombre']


class EventoSerializer(serializers.ModelSerializer):
    categoria_detalle = CategoriaSerializer(
        source='categoria', read_only=True
    )

    etiquetas_detalle = EtiquetaSerializer(
        source='etiquetas', many=True, read_only=True
    )

    organizador = serializers.CharField(
        source='organizador.username', read_only=True
    )

    class Meta:
        model = Evento
        fields = [
            'id',
            'titulo',
            'descripcion',
            'lugar',
            'categoria',
            'categoria_detalle',
            'etiquetas',
            'etiquetas_detalle',
            'organizador'
        ]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['etiquetas'] = sorted(data['etiquetas'])
        data['etiquetas_detalle'] = sorted(
            data['etiquetas_detalle'],
            key=lambda etiqueta: etiqueta['id']
        )
        return data
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

User = get_user_model()


class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, trim_whitespace=False
    )
    password2 = serializers.CharField(
        write_only=True, trim_whitespace=False
    )

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'password', 'password2'
        ]
        read_only_fields = ['id']
        extra_kwargs = {
            'email': {'required': False}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({
                'password2': ['Las contraseñas no coinciden.']
            })

        usuario = User(
            username=attrs['username'],
            email=attrs.get('email', '')
        )

        try:
            validate_password(attrs['password'], usuario)
        except ValidationError as error:
            raise serializers.ValidationError({
                'password': error.messages
            })

        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
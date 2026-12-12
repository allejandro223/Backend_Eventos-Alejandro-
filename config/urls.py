"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


def error_404(request, exception):
    return JsonResponse(
        {"detail": "Recurso no encontrado."},
        status=404
    )


def error_500(request):
    return JsonResponse(
        {"detail": "Error interno del servidor."},
        status=500
    )


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('eventos.urls')),
]

handler404 = error_404
handler500 = error_500
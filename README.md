# Backend Eventos - Evaluación 4

## Información del estudiante

- Estudiante: Alejandro Angulo
- Institución: INACAP
- Carrera: Analista Programador
- Asignatura: Programación Back End

## Descripción del proyecto

API RESTful para la gestión de eventos, desarrollada con Django y Django REST Framework.

## Funcionalidades

- Registro e inicio de sesión.
- Autenticación JWT.
- Gestión de categorías y etiquetas.
- Creación, consulta, edición y eliminación de eventos.
- Paginación, búsqueda y filtros.
- Permisos y seguridad.
- Manejo de códigos de respuesta HTTP.

## Instalación en Windows

Ejecutar los siguientes comandos desde la carpeta del proyecto:

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Generar una clave secreta local:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; from pathlib import Path; Path('.env.secret').write_text(get_random_secret_key(), encoding='utf-8')"
```

Preparar la base de datos e iniciar el servidor:

```powershell
python manage.py migrate
python manage.py check
python manage.py runserver
```

## Dirección de la API

http://127.0.0.1:8000/api/v1/

## Resultados de la evaluación

- 56 de 56 verificaciones correctas.
- 50 de 50 puntos en el diagnóstico realizado antes de proteger la clave secreta.
- Nivel Destacado en los indicadores A1 a A9.
- Frontend original sin modificaciones.

## Declaración de uso de inteligencia artificial

Utilicé ChatGPT como herramienta de apoyo para generar, revisar y corregir el código del Backend.

Se utilizó para implementar la autenticación JWT, paginación, filtros, permisos y operaciones CRUD.

Realicé pruebas en Visual Studio Code y en el navegador. Se corrigieron errores HTTP 405 y se verificó el funcionamiento de la API mediante el diagnóstico de la aplicación.
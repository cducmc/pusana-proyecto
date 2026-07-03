# Pusana

## Descripción

Pusana es una aplicación Django 6.0 para gestionar contenido estático y dinámico en un sitio web. El proyecto utiliza un solo app principal `core` y está preparado para desplegarse en un VPS con Ubuntu, PostgreSQL, Gunicorn y Nginx.

## Requisitos

- Python 3.13+ (recomendado)
- PostgreSQL 15+ (o compatible)
- Ubuntu 22.04+ en producción
- Nginx
- Gunicorn
- `virtualenv` o `venv`

## Instalación local

1. Clona el repositorio:

   ```bash
   git clone <tu-repositorio> .
   ```

2. Crea el entorno virtual:

   ```bash
   python -m venv .venv
   ```

3. Activa el entorno virtual:

   - Windows PowerShell:
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - Windows CMD:
     ```cmd
     .\.venv\Scripts\activate.bat
     ```
   - Linux/macOS:
     ```bash
     source .venv/bin/activate
     ```

4. Instala las dependencias:

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

## Configuración del archivo `.env`

Crea un archivo `.env` en el directorio raíz del proyecto basado en `.env.example`.

```bash
cp .env.example .env
```

Edita `.env` y ajusta los valores según tu entorno local o de producción.

## Variables de entorno requeridas

- `DJANGO_ENV` - `development` o `production`
- `DJANGO_DEBUG` - `True` o `False`
- `DJANGO_SECRET_KEY` - clave secreta de Django
- `DJANGO_ALLOWED_HOSTS` - dominios permitidos, coma separada
- `DJANGO_CSRF_TRUSTED_ORIGINS` - orígenes confiables para CSRF
- `DJANGO_DB_ENGINE` - motor de base de datos
- `DJANGO_DB_NAME` - nombre de la base de datos
- `DJANGO_DB_USER` - usuario de la base de datos
- `DJANGO_DB_PASSWORD` - contraseña de la base de datos
- `DJANGO_DB_HOST` - host de PostgreSQL
- `DJANGO_DB_PORT` - puerto de PostgreSQL
- `DJANGO_LOG_LEVEL` - nivel de logging en producción

## Migraciones

Ejecuta:

```bash
python manage.py migrate
```

## Creación del superusuario

```bash
python manage.py createsuperuser
```

## Ejecución en desarrollo

```bash
python manage.py runserver
```

## Estructura del proyecto

- `core/` - aplicación principal con modelos, vistas, plantillas y estáticos.
- `pusana/` - configuración del proyecto Django y settings separados por entorno.
- `staticfiles/` - directorio de salida para `collectstatic`.
- `media/` - directorio para archivos subidos en producción.
- `requirements.txt` - dependencias del proyecto.
- `.env.example` - ejemplo de variables de entorno.

## Preparación para producción

1. Configura las variables de entorno en el VPS.
2. Instala las dependencias del proyecto.
3. Asegura `DJANGO_ENV=production` y `DJANGO_DEBUG=False`.
4. Ejecuta migraciones:

   ```bash
   python manage.py migrate
   ```

5. Genera archivos estáticos:

   ```bash
   python manage.py collectstatic --noinput
   ```

6. Configura Gunicorn como servicio systemd para servir la aplicación.
7. Configura Nginx para servir `/static/` y `/media/` directamente, y proxy_pass a Gunicorn para el resto.

> Nota: Este proyecto no utiliza WhiteNoise. Nginx debe encargarse de servir los archivos estáticos y multimedia en producción.

## Configuración de Gunicorn

Gunicorn es el servidor WSGI recomendado para este proyecto en producción.

Ejemplo de comando para iniciar Gunicorn:

```bash
gunicorn --workers 3 --bind unix:/path/to/pusana.sock pusana.wsgi:application
```

Reemplaza `/path/to/pusana.sock` con la ruta real del socket Unix que usarás en el VPS.

### Servicio systemd básico

Crea un archivo de servicio como `gunicorn.service`:

```ini
[Unit]
Description=gunicorn daemon for Pusana
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/pusana-proyecto
ExecStart=/path/to/pusana-proyecto/.venv/Scripts/gunicorn --workers 3 --bind unix:/path/to/pusana.sock pusana.wsgi:application

[Install]
WantedBy=multi-user.target
```

Ajusta `User`, `Group`, `WorkingDirectory` y la ruta al ejecutable de Gunicorn según tu VPS.

### Verificaciones WSGI

- `pusana/wsgi.py` está configurado correctamente con:
  - `os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pusana.settings')`
  - `application = get_wsgi_application()`
- No se utiliza ASGI ni configuraciones incompatibles con Gunicorn.

## Configuración de Nginx

En producción, Nginx debe servir:

- `STATIC_ROOT` en la ruta `/static/`
- `MEDIA_ROOT` en la ruta `/media/`

El resto del tráfico se envía a Gunicorn mediante `proxy_pass`.

## Comandos útiles

- `python manage.py check`
- `python manage.py check --deploy`
- `python manage.py makemigrations`
- `python manage.py migrate`
- `python manage.py createsuperuser`
- `python manage.py collectstatic --noinput`

## Notas de despliegue

- No se utiliza WhiteNoise. Nginx debe servir los archivos estáticos y multimedia.
- El archivo `.env` nunca debe incluirse en el control de versiones.
- Usa PostgreSQL en producción con `psycopg2` o `psycopg2-binary` según tu entorno.

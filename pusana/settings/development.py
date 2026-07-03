from .base import *

DEBUG = True
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'django-insecure-_5n=o=+kp&_m=!s^l2n+n-re24c9)em)b6*gyc&yekn6pq+g18')

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
]
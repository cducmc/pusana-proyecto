import os
from pathlib import Path

env = os.getenv("DJANGO_ENV", "development")

if env != "production":
    from dotenv import load_dotenv
    PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
    load_dotenv(PROJECT_ROOT / '.env')

if env == "production":
    from .production import *
else:
    from .development import *
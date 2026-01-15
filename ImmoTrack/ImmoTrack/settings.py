from pathlib import Path
import os
from dotenv import load_dotenv

# Load .env
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


# ============================
# SECURITY
# ============================

SECRET_KEY = 'django-insecure-CHANGE-ME'

DEBUG = True

ALLOWED_HOSTS = []


# ============================
# APPLICATIONS
# ============================

INSTALLED_APPS = [
     'django.contrib.sessions',   # 🔥 REQUIRED
    'django.contrib.staticfiles',
    'ImmoTrackApp',                # Our app
]


# ============================
# MIDDLEWARE
# ============================

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
]



# ============================
# URLS
# ============================

ROOT_URLCONF = 'ImmoTrack.urls'


# ============================
# TEMPLATES
# ============================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
            ],
        },
    },
]


# ============================
# WSGI
# ============================

WSGI_APPLICATION = 'ImmoTrack.wsgi.application'


# ============================
# DATABASE
# ============================
# ❌ NO SQLITE
# ❌ NO POSTGRES
# ❌ NO MYSQL
# We use ONLY Neo4j
DATABASES = {}


# ============================
# PASSWORD VALIDATION
# ============================
# We will hash manually using bcrypt
AUTH_PASSWORD_VALIDATORS = []


# ============================
# INTERNATIONALIZATION
# ============================

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# ============================
# STATIC FILES
# ============================

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"]


# ============================
# DEFAULT PRIMARY KEY
# ============================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ============================
# NEO4J CONFIG
# ============================

NEO4J_CONFIG = {
    "URI": os.getenv("NEO4J_URI", "bolt://localhost:7687"),
    "USER": os.getenv("NEO4J_USER", "neo4j"),
    "PASSWORD": os.getenv("NEO4J_PASSWORD"),
}

SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

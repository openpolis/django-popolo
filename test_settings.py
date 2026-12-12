"""
Impostazioni minime per i test di django-popolo.

Servono PostGIS e le variabili d'ambiente POPOLO_TEST_DB_* (valori predefiniti fra parentesi):
host (localhost), porta (5432), utente (postgres), password (vuota). L'utente deve poter creare il database
di test e l'estensione postgis.

    django-admin test --pythonpath=. --settings=test_settings popolo.tests
"""
import os

DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "NAME": os.environ.get("POPOLO_TEST_DB_NAME", "popolo"),
        "HOST": os.environ.get("POPOLO_TEST_DB_HOST", "localhost"),
        "PORT": os.environ.get("POPOLO_TEST_DB_PORT", "5432"),
        "USER": os.environ.get("POPOLO_TEST_DB_USER", "postgres"),
        "PASSWORD": os.environ.get("POPOLO_TEST_DB_PASSWORD", ""),
    }
}
INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.gis",
    "popolo.apps.PopoloNoAdminConfig",
]

SITE_ID = 1
SECRET_KEY = "solo-per-i-test"
ROOT_URLCONF = "popolo.urls"
USE_TZ = True  # come in OPDM
TIME_ZONE = "Europe/Rome"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

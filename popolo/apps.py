from django.apps import AppConfig


class PopoloConfig(AppConfig):
    """
    Default "popolo" app configuration.
    """

    default = True  # al posto di default_app_config, tolto in Django 4.1: apps.py ha due configurazioni
    name = "popolo"
    verbose_name = "Popolo"
    # le chiavi primarie restano AutoField (int): con BigAutoField come DEFAULT_AUTO_FIELD del progetto
    # Django genererebbe migrazioni che cambiano il tipo di tutte le chiavi
    default_auto_field = "django.db.models.AutoField"

    def ready(self):
        from popolo import admin
        from popolo import signals

        admin.register()  # Register models in admin site
        signals.connect()  # Connect the signals


class PopoloNoAdminConfig(PopoloConfig):
    """
    Alternate "popolo" app configuration which doesn't load the admin site.

    Useful in tests.
    """

    default = False  # altrimenti eredita default = True e Django trova due configurazioni predefinite

    def ready(self):
        from popolo import signals

        signals.connect()  # Just connect the signals

from django.apps import AppConfig

class UsersAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users_app'

    def ready(self):
        # L'import doit impérativement être ICI, pas en haut du fichier
        import users_app.signals 
        
        # Si tu as un scheduler, importe-le aussi ici
        import users_app.scheduler

        try:
            from .scheduler import start
            start()
        except ImportError:
            pass
from apscheduler.schedulers.background import BackgroundScheduler
from django_apscheduler.jobstores import DjangoJobStore
from django.utils import timezone

def start():
    scheduler = BackgroundScheduler()
    scheduler.add_jobstore(DjangoJobStore(), "default")
    
    if not scheduler.running:
        scheduler.start()

def schedule_card_generation(user_id):
    """
    Lance la tâche de génération de carte immédiatement en arrière-plan.
    """
    from .utils import generer_carte_membre_pdf
    from .models import User
    
    scheduler = BackgroundScheduler()
    user = User.objects.get(id=user_id)
    
    # On planifie pour 'maintenant'
    scheduler.add_job(
        generer_carte_membre_pdf,
        trigger='date',
        run_date=timezone.now(),
        args=[user],
        id=f"gen_card_{user.matricule}",
        replace_existing=True
    )
    scheduler.start()
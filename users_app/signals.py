from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import EmailMessage
from django.conf import settings
from .models import User
from .utils import generer_carte_membre_pdf
import os

@receiver(post_save, sender=User)
def traiter_nouveau_membre(sender, instance, created, **kwargs):
    if created:
        pdf_path = generer_carte_membre_pdf(instance)
        
        # Envoi à l'adresse demandée
        email = EmailMessage(
            subject=f"Nouveau Membre CERCHIM : {instance.matricule}",
            body=f"Nouvelle inscription de {instance.first_name} {instance.last_name}.\nType: {'Dirigeant' if instance.is_dirigeant else 'Membre'}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=["israelilunga965@gmail.com"]
        )
        #if pdf_path and os.path.exists(pdf_path):
        #    email.attach_file(pdf_path)

        if os.path.exists(pdf_path):
            email.attach_file(pdf_path) # Décommente ceci une fois Gmail OK
        
        try:
            email.send()
        except Exception as e:
            print(f"Erreur Email : {e}")
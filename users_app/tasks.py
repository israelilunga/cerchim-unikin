from celery import shared_task
from django.template.loader import render_to_string
from django.core.mail import EmailMessage
from django.core.files.base import ContentFile
from weasyprint import HTML
import requests
from django.conf import settings
from django.contrib.auth import get_user_model

@shared_task
def send_card_email_task(user_id):
    User = get_user_model()
    try:
        user = User.objects.get(id=user_id)
        email = EmailMessage(
            subject="Bienvenue au CERCHIM - Votre Carte de Membre",
            body=f"Bonjour {user.first_name},\n\nVotre inscription est validée. Votre matricule est {user.matricule}.\nVous trouverez votre carte de membre en pièce jointe.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[user.email],
        )
        if user.member_card:
            email.attach_file(user.member_card.path)
        email.send()
        return "Email Sent"
    except Exception as e:
        return f"Error: {e}"

@shared_task
def process_post_registration_task(user_id):
    User = get_user_model()
    try:
        user = User.objects.get(id=user_id)
        # On ne passe plus 'p': profile car tout est dans 'u': user
        html_string = render_to_string('users_app/card_template.html', {'u': user})
        pdf_file = HTML(string=html_string).write_pdf()
        
        user.member_card.save(f"card_{user.matricule}.pdf", ContentFile(pdf_file))
        user.save()
        return "Card Generated"
    except Exception as e:
        return f"Error: {e}"
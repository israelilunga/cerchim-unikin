from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import User
from django.http import FileResponse
import os
from django.conf import settings
from .forms import UserRegistrationForm
from django.contrib import messages

@login_required
def telecharger_carte(request):
    if request.user.member_card:
        return FileResponse(
            request.user.member_card.open('rb'), 
            as_attachment=True, 
            filename=f"Carte_{request.user.matricule}.pdf"
        )
    messages.error(request, "La carte n'est pas encore prête.")
    return redirect('users_app:profil')

@login_required
def profil_view(request):
    return render(request, 'users_app/profile.html', {'user': request.user})

def register(request):
    if request.user.is_authenticated:
        return redirect('users_app:profil')
        
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST, request.FILES)
        is_dirigeant = request.POST.get('is_dirigeant') == 'on'
        admin_password = request.POST.get('admin_password')

        if form.is_valid():
            # Vérification sécurité pour les dirigeants
            if is_dirigeant and admin_password != "CERCHIM2024":
                messages.error(request, "Code secret incorrect pour le statut Dirigeant.")
                return render(request, 'users_app/login.html', {'form': form})

            user = form.save(commit=False)
            
            # On récupère le choix du dirigeant
            user.is_dirigeant = is_dirigeant
            if is_dirigeant:
                user.type_dirigeant = request.POST.get('type_dirigeant')
            
            try:
                user.save()
                login(request, user)
                messages.success(request, f"Bienvenue ! Votre matricule de connexion est : {user.matricule}")
                return redirect('users_app:profil')
            except Exception as e:
                messages.error(request, f"Erreur lors de l'enregistrement : {e}")
    else:
        form = UserRegistrationForm()
        
    return render(request, 'users_app/login.html', {'form': form})

def membre_list(request):
    membres = User.objects.exclude(is_dirigeant=True).order_by('-date_joined')
    #membres = User.objects.filter(est_verifie=True, is_dirigeant=False).order_by('last_name')
    return render(request, 'users_app/membre_list.html', {'membres': membres})

def leaders_list(request):
    #liste_dirigeants = User.objects.filter(is_dirigeant=True).order_by('last_name')
    leaders = User.objects.filter(is_dirigeant=True).order_by('last_name')
    return render(request, 'users_app/leaders_list.html', {'leaders': leaders})

def dashboard_stats(request):
    return render(request, 'users_app/dashboard.html')

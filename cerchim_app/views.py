from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied

User = get_user_model()

def apropos(request):
    # Données statiques pour l'histoire
    dirigeants_historiques = [
        {'nom': 'Aaron FEZA', 'role': 'Président'},
        {'nom': 'Dieudonné MASANDA', 'role': 'Secrétaire'}
    ]
    return render(request, 'cerchim_app/about.html', {
        'historique': dirigeants_historiques
    })

@login_required
def dashboard_stats(request):
    # Seuls les dirigeants accèdent aux stats
    if not request.user.is_dirigeant:
        raise PermissionDenied

    membres = User.objects.all().order_by('promotion', 'last_name')
    
    # Calcul des stats par promotion
    stats = {
        'total': membres.count(),
        'L1': membres.filter(promotion='L1').count(),
        'L2': membres.filter(promotion='L2').count(),
        'L3': membres.filter(promotion='L3').count(),
        'M1': membres.filter(promotion='M1').count(),
        'M2': membres.filter(promotion='M2').count(),
    }
    
    return render(request, 'cerchim_app/dashboard.html', {
        'membres': membres,
        'stats': stats
    })

def home_gate(request):
    if request.user.is_authenticated:
        return redirect('posts_app:post_list')
    return render(request, 'cerchim_app/welcome_gate.html')

def about(request): 
    content = {
        'apropos' : apropos
    }
    return render(request, 'cerchim_app/about.html', content)

def contact(request):
    content = {}
    return render(request, 'cerchim_app/contact.html')
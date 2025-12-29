from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts_app/post_list.html', {'posts': posts})

@login_required
def post_create(request):
    if request.method == 'POST':
        confirm_password = request.POST.get('confirm_password')
        
        # Vérification de sécurité avant de poster
        if not request.user.check_password(confirm_password):
            messages.error(request, "Mot de passe de sécurité incorrect.")
            return render(request, 'posts_app/post_form.html')

        Post.objects.create(
            author=request.user,
            title=request.POST.get('titre'),
            content=request.POST.get('contenu'),
            image=request.FILES.get('image')
        )
        messages.success(request, "Publication réussie !")
        return redirect('post_list')
        
    return render(request, 'posts_app/new_post_form.html')
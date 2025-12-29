from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from cerchim_app.views import apropos # Import direct pour la page d'accueil/à propos

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('posts_app.urls', namespace='posts_app')),
    path('users/', include('users_app.urls', namespace='users_app')),
    path('cerchim/', include('cerchim_app.urls', namespace='cerchim_app')),
    path('apropos/', apropos, name='about'),
] 

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

class UserAdmin(BaseUserAdmin):
    model = User
    
    list_display = (
        'matricule', 
        'username', 
        'last_name', 
        'postnom', 
        'role_affichage', 
        'promotion', 
        'est_verifie', 
        'is_staff'
    )
    

    list_filter = ('is_dirigeant', 'type_dirigeant', 'promotion', 'est_verifie', 'is_staff')
    
    
    fieldsets = (
        ('Identifiants de connexion', {
            'fields': ('matricule', 'username', 'password')
        }),
        ('Informations Personnelles', {
            'fields': ('first_name', 'last_name', 'postnom', 'email', 'sexe', 'date_naissance', 'photo')
        }),
        ('Parcours Académique', {
            'fields': ('promotion',)
        }),
        ('Statut et Responsabilités', {
            'fields': ('is_dirigeant', 'type_dirigeant', 'est_verifie')
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Dates importantes', {
            'fields': ('last_login', 'date_joined')
        }),
    )


    readonly_fields = ('matricule',)

    search_fields = ('matricule', 'username', 'last_name', 'email')
    ordering = ('matricule',)

    def role_affichage(self, obj):
        if obj.is_dirigeant:
            return f"Dirigeant ({obj.get_type_dirigeant_display()})"
        return "Membre Simple"
    role_affichage.short_description = 'Rôle / Responsabilité'

try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

admin.site.register(User, UserAdmin)
from django.contrib import admin
from .models import AuditLog, ConfigurationSite

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'utilisateur', 'action', 'ip_address')
    list_filter = ('timestamp', 'action')
    search_fields = ('utilisateur__username', 'action', 'details')
    readonly_fields = ('timestamp', 'utilisateur', 'action', 'details', 'ip_address')

    def has_add_permission(self, request):
        return False

@admin.register(ConfigurationSite)
class ConfigurationSiteAdmin(admin.ModelAdmin):
    list_display = ('nom_du_site', 'whatsapp_contact', 'email_contact', 'maintenance_active')
    
    def has_add_permission(self, request):
        if ConfigurationSite.objects.exists():
            return False
        return True

    def has_delete_permission(self, request, obj=None):
        return False

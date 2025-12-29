from django.db import models
from django.conf import settings

class AuditLog(models.Model):
    action = models.CharField(max_length=255)
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    details = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ['-timestamp']
        verbose_name = "Journal d'activité"
        verbose_name_plural = "Journaux d'activités"

class ConfigurationSite(models.Model):
    nom_du_site = models.CharField(max_length=100, default="CERCHIM")
    whatsapp_contact = models.CharField(max_length=20, default="0972070162")
    email_contact = models.EmailField(default="admin@cerchim.com")
    frais_inscription = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    maintenance_active = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Configuration Générale"
        verbose_name_plural = "Configuration Générale"

    def save(self, *args, **kwargs):
        self.pk = 1
        super(ConfigurationSite, self).save(*args, **kwargs)

    def __str__(self):
        return "Paramètres du site"
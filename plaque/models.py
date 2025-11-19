from django.db import models
from django.conf import settings

from django.dispatch import receiver
from django.db.models.signals import post_save


class Plaque(models.Model):
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True, null=True)
    nom_conducteur = models.CharField(max_length=50)
    prenom_conducteur = models.CharField(max_length=50)
    date_de_naissance = models.DateField(null=True, blank=True)
    numero_permis = models.CharField(max_length=50)
    matricule = models.CharField(max_length=50, blank=True)
    date_exp_permis = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.nom_conducteur} {self.prenom_conducteur}"
    
 
# Profile lié à l'utilisateur Django, contient phone_number et matricule
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField("numéro de téléphone", max_length=20, blank=True)
    matricule = models.CharField("matricule", max_length=50, blank=True)

    def __str__(self):
        return f"Profile de {self.user.username}"

# Signals: créer / mettre à jour le profile automatiquement
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        # assure que le profile existe et est sauvé
        try:
            instance.profile.save()
        except Profile.DoesNotExist:
            Profile.objects.create(user=instance)
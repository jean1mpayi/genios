from django.contrib import admin
from django.utils.html import format_html
from .models import Plaque

@admin.register(Plaque)
class PlaqueAdmin(admin.ModelAdmin):
    list_display = ('nom_conducteur', 'prenom_conducteur', 'numero_permis', 'photo_tag', 'date_de_naissance', 'matricule', 'date_exp_permis',)
    readonly_fields = ('photo_tag',)
    fields = ('nom_conducteur', 'prenom_conducteur', 'photo', 'photo_tag', 'numero_permis', 'date_de_naissance', 'matricule', 'date_exp_permis',)

    def photo_tag(self, obj):
        # Vérifie qu'il y a bien un fichier avant d'appeler .url
        if obj and obj.photo and getattr(obj.photo, 'url', None):
            return format_html('<img src="{}" style="max-height:100px; border-radius:4px;"/>', obj.photo.url)
        return "-"
    photo_tag.short_description = 'Photo'
    
    from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Profile

# Inline pour afficher/edit le profile depuis l'admin User
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name = 'Profile conducteur'
    fk_name = 'user'

# Désenregistrer et ré-enregistrer le User admin pour inclure l'inline
admin.site.unregister(User)

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)

    # Optionnel : afficher des colonnes utiles
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    # S'assure que l'inline apparaisse pour l'utilisateur courant
    def get_inline_instances(self, request, obj=None):
        inline_instances = []
        for inline_class in self.inlines:
            inline = inline_class(self.model, self.admin_site)
            inline_instances.append(inline)
        return inline_instances
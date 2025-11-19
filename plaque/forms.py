from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Profile

BASE_INPUT_CLASSES = (
    "block w-full px-3 py-2 border rounded-md shadow-sm placeholder-gray-400 "
    "focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 "
    "bg-white text-gray-900"
)


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")
    first_name = forms.CharField(required=False, label="Prénom")
    last_name = forms.CharField(required=False, label="Nom")
    phone_number = forms.CharField(required=False, label="Numéro de téléphone", max_length=20)
    matricule = forms.CharField(required=False, label="Matricule", max_length=50)

    class Meta:
        model = User
        fields = ("username", "email", "first_name", "last_name", "password1", "password2", "phone_number", "matricule")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        placeholders = {
            'username': "Nom d'utilisateur",
            'email': 'adresse@example.com',
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'phone_number': '+33 6 12 34 56 78',
            'matricule': 'EX: ABC123',
            'password1': 'Mot de passe',
            'password2': 'Confirmation du mot de passe',
        }

        for name, field in self.fields.items():
            existing_attrs = field.widget.attrs or {}
            existing_classes = existing_attrs.get('class', '')
            placeholder = placeholders.get(name, existing_attrs.get('placeholder', ''))
            autocomplete = 'off'
            if name == 'username':
                autocomplete = 'username'
            elif name in ('password1', 'password2'):
                autocomplete = 'new-password'
            elif name == 'email':
                autocomplete = 'email'
            field.widget.attrs.update({
                'class': (existing_classes + " " + BASE_INPUT_CLASSES).strip(),
                'placeholder': placeholder,
                'autocomplete': autocomplete,
            })

        # libellés plus lisibles
        self.fields['username'].label = "Nom d'utilisateur"
        self.fields['email'].label = "Adresse email"
        self.fields['password1'].label = "Mot de passe"
        self.fields['password2'].label = "Confirmez le mot de passe"

    def save(self, commit=True):
        user = super().save(commit=commit)
        # create or update related Profile fields
        profile, created = Profile.objects.get_or_create(user=user)
        profile.phone_number = self.cleaned_data.get('phone_number', '') or profile.phone_number
        profile.matricule = self.cleaned_data.get('matricule', '') or profile.matricule
        if commit:
            profile.save()
        return user


class TailwindAuthenticationForm(AuthenticationForm):
    """
    AuthenticationForm stylisé avec Tailwind pour un rendu cohérent.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        placeholders = {
            'username': "Nom d'utilisateur ou email",
            'password': 'Mot de passe',
        }

        for name, field in self.fields.items():
            existing_attrs = field.widget.attrs or {}
            existing_classes = existing_attrs.get('class', '')
            placeholder = placeholders.get(name, existing_attrs.get('placeholder', ''))
            autocomplete = 'username' if name == 'username' else 'current-password' if name == 'password' else ''
            field.widget.attrs.update({
                'class': (existing_classes + " " + BASE_INPUT_CLASSES).strip(),
                'placeholder': placeholder,
                'autocomplete': autocomplete,
            })


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs.update({
                'class': (existing + " " + BASE_INPUT_CLASSES).strip(),
                'placeholder': field.label,
                'autocomplete': field.widget.attrs.get('autocomplete', '')
            })


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone_number', 'matricule']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs.update({
                'class': (existing + " " + BASE_INPUT_CLASSES).strip(),
                'placeholder': field.label,
            })
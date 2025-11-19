from django.shortcuts import render, get_object_or_404
from .models import *
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    
    plaque = Plaque.objects.all()
    
    return render(request, "plaque/index.html", {"plaque" : plaque})
@login_required
def apropos(request, plaque_id, ):
    plaque = get_object_or_404(Plaque, id=plaque_id)
    
    return render(request, "plaque/apropos.html", {"plaque" : plaque})
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView, LogoutView

from .forms import UserRegistrationForm, UserUpdateForm, ProfileUpdateForm, TailwindAuthenticationForm
from .models import Profile

class CustomLoginView(LoginView):
    """
    LoginView qui redirige vers le profil une fois connecté.
    """
    template_name = 'plaque/login.html'
    authentication_form = TailwindAuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        # redirige toujours vers la page de profil après login
        return reverse_lazy('plaque:profile')


class CustomLogoutView(LogoutView):
    """
    Déconnexion simple, redirige vers la page d'accueil.
    """
    next_page = '/'


def register(request):
    """
    Inscription : crée l'utilisateur, l'authentifie et le connecte,
    puis redirige vers la page de profil.
    """
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()  # le mot de passe est hashé correctement
            # authentifie et connecte l'utilisateur immédiatement
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(request, username=username, password=raw_password)
            if user is not None:
                login(request, user)
                messages.success(request, "Compte créé et connecté avec succès.")
                return redirect('plaque:profile')
            else:
                # fallback : redirige vers login si échec d'authentification
                messages.warning(request, "Compte créé, veuillez vous connecter.")
                return redirect('plaque:login')
        else:
            messages.error(request, "Corrigez les erreurs dans le formulaire.")
    else:
        form = UserRegistrationForm()
    return render(request, 'plaque/register.html', {'form': form})


@login_required
def profile_view(request):
    """
    Affiche la page de profil de l'utilisateur connecté.
    """
    user = request.user
    profile, created = Profile.objects.get_or_create(user=user)
    context = {
        'user_obj': user,
        'profile': profile,
    }
    return render(request, 'plaque/profile.html', context)


@login_required
def profile_edit(request):
    """
    Permet à l'utilisateur connecté de modifier son User + Profile.
    """
    user = request.user
    profile, created = Profile.objects.get_or_create(user=user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=user)
        p_form = ProfileUpdateForm(request.POST, instance=profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, "Votre profil a été mis à jour.")
            return redirect('plaque:profile')
        else:
            messages.error(request, "Corrigez les erreurs dans le formulaire.")
    else:
        u_form = UserUpdateForm(instance=user)
        p_form = ProfileUpdateForm(instance=profile)

    return render(request, 'plaque/profile_edit.html', {'u_form': u_form, 'p_form': p_form})
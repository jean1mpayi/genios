
from django.contrib import admin
from django.urls import path, include
from . import views

app_name = 'plaque'

urlpatterns = [
    
    #path('', views.home, name='home'),
    path ('apropos/<int:plaque_id>/', views.apropos, name='apropos'),
    path('register/', views.register, name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),

]

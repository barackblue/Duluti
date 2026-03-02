from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LogoutView
from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('', land_view, name='land'),
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', my_profile, name='my_profile'),
    path("profile/<str:username>/", views.profile_view, name="profile"),
]

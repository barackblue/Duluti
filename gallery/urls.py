from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('gallery/', gallery_view, name='gallery'),
    path('download/<int:memory_id>/', download_memory, name='download_memory'),
    path('toggle/<int:memory_id>/', toggle_public, name='toggle_public'),
    path('memory/<int:memory_id>/delete/', views.delete_memory, name='delete_memory'), 
]
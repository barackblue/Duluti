from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
handler404 = 'accounts.views.custom_404_view'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),  # include accounts app
    path('', include('gallery.urls')),  # include gallery app
    path('', include('chat.urls')),  # include chat app
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
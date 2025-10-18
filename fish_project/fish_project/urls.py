# fish_project/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include your app URLs
    path('', include('auction.urls')),  # Homepage
    path('users/', include('users.urls')), # All user-related paths
]

# This is CRITICAL for serving images (like catch photos) during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.messages import api
from django.urls import path, include

from config import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('index.urls')),
    path('contact/', include('contact.urls')),
    path('about/', include('about.urls')),
    path('article/', include('article.urls')),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from apps.accounts.views import health

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("api/health", health, name="api-health"),
    path("", include("apps.public_site.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("tickets.auth_urls")),
    path("", include("tickets.urls")),
]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # This should be included for /api/auth/ routes
    path('api/', include('app.urls')),      # This should handle all other API routes
]

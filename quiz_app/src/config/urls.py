from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('quiz.urls')),
    path('api/', include('quiz.api_urls')),
    path('categories/', include('categories.urls')),
]

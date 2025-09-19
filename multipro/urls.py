from django.contrib import admin
from django.urls import path, include  # include is important

urlpatterns = [
    path('admin/', admin.site.urls),
    path('testapp1/', include('testapp1.urls')),   # Include blog app's urls
    path('shop/', include('shop.urls')),   # Include shop app's urls
]

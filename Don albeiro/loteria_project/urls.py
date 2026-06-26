"""
URL configuration for loteria_project project.
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    # Panel de administración de Django
    path('admin/', admin.site.urls),

    # Página principal del sitio → templates/index.html
    path('', TemplateView.as_view(template_name='index.html'), name='index'),

    # URLs de la app loteria → loteria/urls.py
    path('loteria/', include('loteria.urls')),
]

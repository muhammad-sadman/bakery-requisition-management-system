"""
URL configuration for bakery_requisition project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.urls import path, include
from bakery import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('bakery.urls')), # This line connects the file above
    path('submit/', views.submit_requisition, name='submit_requisition'),
    path('history/', views.requisition_history, name='requisition_history'),
    path('login/', auth_views.LoginView.as_view(template_name='requisitions/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),


]


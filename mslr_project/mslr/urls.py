"""
URL configuration for mslr project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path, include
from referendum import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.voter_register, name='register'),
    path('login/', views.voter_login, name='login'),
    path('logout/', views.voter_logout, name='logout'),
    path('dashboard/', views.voter_dashboard, name='voter_dashboard'),
    path('vote/<int:referendum_id>/', views.cast_vote, name='cast_vote'),
    path('qr-test/', views.qr_test, name='qr_test'),
    path('ec/login/', views.ec_login, name='ec_login'),
    path('ec/dashboard/', views.ec_dashboard, name='ec_dashboard'),
    path('ec/referendum/create/', views.ec_create_referendum, name='ec_create_referendum'),
    path('ec/referendum/<int:referendum_id>/edit/', views.ec_edit_referendum, name='ec_edit_referendum'),
    path('ec/referendum/<int:referendum_id>/toggle/', views.ec_toggle_referendum, name='ec_toggle_referendum'),
    path('ec/referendum/<int:referendum_id>/close/', views.ec_close_referendum, name='ec_close_referendum'),
    path('mslr/', include('referendum.api_urls')),
]

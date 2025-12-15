from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('qr-image/', views.qr_image, name='qr_image'),
    path('p/<slug:slug>/', views.profile_links, name='profile_links'),
]

from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.home, name='home'),
    path('lodge/', views.lodge_report, name='lodge_report'),
    path('confirmation/', views.confirmation, name='confirmation'),
]

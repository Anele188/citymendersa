from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('profile/', views.profile, name='profile'),
    path('my-reports/', views.my_reports, name='my_reports'),
]

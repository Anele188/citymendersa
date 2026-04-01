from django.shortcuts import render
from django.http import HttpResponse

def profile(request):
    return HttpResponse("Profile Page - Coming Soon")

def my_reports(request):
    return HttpResponse("My Reports Page - Coming Soon")

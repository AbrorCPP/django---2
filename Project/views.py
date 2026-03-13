from django.shortcuts import render

def home_page(request):
    return render(request, 'home_page.html')

def login_page(request):
    return render(request, 'login_page.html')

def profile_page(request):
    return render(request, 'profile_page.html')
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout

def main_page(request):
    return render(request, "main_page.html")

def contact_page(request):
    return render(request, "contact_page.html")

def services(request):
    return render(request, "services.html")

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("main_page")
        else:
            return render(request, "login.html", {"error": "Username yoki password xato"})

    return render(request, "login.html")

def logout_page(request):
    logout(request)
    return redirect("main_page")

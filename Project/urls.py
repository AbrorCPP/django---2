from django.urls import path
from django.contrib import admin
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path("", views.main_page, name = "main_page"),
    path("contact/",views.contact_page, name = "contact_page"),
    path("login/",views.login_page, name = "login_page"),
    path("service/",views.services, name = "services"),
    path("logout/",views.logout_page, name = "logout_page"),
]
from django.urls import path
from . import views

urlpatterns = [
    path(route="", view=views.home_page),
    path(route="login/", view=views.login_page),
    path(route="profile/", view=views.profile_page),
]



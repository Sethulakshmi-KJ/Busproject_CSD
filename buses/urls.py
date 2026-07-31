from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("", views.Home, name='Home'),
    path("add_bus/", views.add_bus, name="add_bus"),
    path("view_buses/", views.view_buses, name="view_buses"),
    path("edit_bus/<int:id>/", views.edit_bus, name="edit_bus"),
    path("delete_bus/<int:id>/", views.delete_bus, name="delete_bus"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.login_user, name="login"),
    path("logout/", views.logout_user, name="logout"),

    
]
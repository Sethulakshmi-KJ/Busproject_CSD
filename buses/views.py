from django.shortcuts import render,redirect,get_object_or_404
from .models import Bus
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required

def Home(request):
    return render(request,"Home.html")
def add_bus(request):
    if request.method == "POST":
        bus_number = request.POST.get("bus_number")
        route = request.POST.get("route")
        driver_name = request.POST.get("driver_name")
        capacity = request.POST.get("capacity")

        Bus.objects.create(
            bus_number=bus_number,
            route=route,
            driver_name=driver_name,
            capacity=capacity
        )

        return redirect("view_buses")

    return render(request, "add_bus.html")

def view_buses(request):
    buses = Bus.objects.all()
    return render(request, "view_buses.html", {"buses": buses})

def edit_bus(request, id):
    bus = get_object_or_404(Bus, id=id)

    if request.method == "POST":
        bus.bus_number = request.POST.get("bus_number")
        bus.route = request.POST.get("route")
        bus.driver_name = request.POST.get("driver_name")
        bus.capacity = request.POST.get("capacity")
        bus.save()

        return redirect("view_buses")

    return render(request, "edit_bus.html", {"bus": bus})

def delete_bus(request, id):
    bus = get_object_or_404(Bus, id=id)
    bus.delete()
    return redirect("view_buses")

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "signup.html", {"form": form})


def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("view_buses")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")
# Create your views here.
@login_required
def add_bus(request):
    if request.method == "POST":
        bus_number = request.POST.get("bus_number")
        route = request.POST.get("route")
        driver_name = request.POST.get("driver_name")
        capacity = request.POST.get("capacity")

        Bus.objects.create(
            bus_number=bus_number,
            route=route,
            driver_name=driver_name,
            capacity=capacity
        )
        return redirect("view_buses")

    return render(request, "add_bus.html")


@login_required
def view_buses(request):
    buses = Bus.objects.all()
    return render(request, "view_buses.html", {"buses": buses})


@login_required
def edit_bus(request, id):
    bus = get_object_or_404(Bus, id=id)

    if request.method == "POST":
        bus.bus_number = request.POST.get("bus_number")
        bus.route = request.POST.get("route")
        bus.driver_name = request.POST.get("driver_name")
        bus.capacity = request.POST.get("capacity")
        bus.save()

        return redirect("view_buses")

    return render(request, "edit_bus.html", {"bus": bus})


@login_required
def delete_bus(request, id):
    bus = get_object_or_404(Bus, id=id)
    bus.delete()
    return redirect("view_buses")


def logout_user(request):
    logout(request)
    return redirect("login")

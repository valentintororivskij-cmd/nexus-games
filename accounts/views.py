from django.shortcuts import render
from cart.cart import merge_session_cart
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm
from django.contrib.auth import authenticate
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import UserProfile 
from django_ratelimit.decorators import ratelimit
def logout_view(request):
    if request.method == "POST":
        logout(request)

    return redirect("home")
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


@ratelimit(key="ip", rate="5/m", method="POST", block=True)
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            merge_session_cart(request, user)
            return redirect("home")

        return render(request, "accounts/login.html", {
            "error": "Неправильний логін або пароль"
        })

    return render(request, "accounts/login.html")


@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    return render(request, "accounts/profile.html", {
        "profile": profile
    })
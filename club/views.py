from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import Enrollment


def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("profile")
    return render(request, "club/login.html", {"form": form})


@login_required
def profile_view(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, "club/profile.html", {"enrollments": enrollments})


@require_POST
def logout_view(request):
    logout(request)
    return redirect("login")


def register_view(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("login")
    return render(request, "club/signup.html", {"form": form})

from django.shortcuts import render, get_object_or_404, redirect
from .models import Alien
from .forms import AlienForm
from django.views.generic import LoginView, ListView, DetailView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin   # 👈 added


class Home(LoginView):
    template_name = 'home.html'


def about(request):
    return render(request, "about.html")


@login_required
def alien_list(request):
    aliens = Alien.objects.filter(user=request.user)
    return render(request, 'my_app/alien_list.html', {'aliens': aliens})


@login_required
def alien_detail(request, pk):
    alien = get_object_or_404(Alien, pk=pk, user=request.user)
    return render(request, "my_app/alien_detail.html", {"alien": alien})


@login_required
def alien_create(request):
    if request.method == "POST":
        form = AlienForm(request.POST)
        if form.is_valid():
            alien = form.save(commit=False)
            alien.user = request.user
            alien.save()
            return redirect("alien_list")
    else:
        form = AlienForm()
    return render(request, "my_app/alien_form.html", {"form": form})


@login_required
def alien_update(request, pk):
    alien = get_object_or_404(Alien, pk=pk, user=request.user)
    if request.method == "POST":
        form = AlienForm(request.POST, instance=alien)
        if form.is_valid():
            form.save()
            return redirect("alien_detail", pk=alien.pk)
    else:
        form = AlienForm(instance=alien)
    return render(request, "my_app/alien_form.html", {"form": form})


@login_required
def alien_delete(request, pk):
    alien = get_object_or_404(Alien, pk=pk, user=request.user)
    if request.method == "POST":
        alien.delete()
        return redirect("alien_list")
    return render(request, "my_app/alien_confirm_delete.html", {"alien": alien})


def signup(request):
    error_message = ''
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('alien_list')
        else:
            error_message = 'Invalid sign up - try again'
    form = UserCreationForm()
    context = {'form': form, 'error_message': error_message}
    return render(request, 'registration/signup.html', context)

from django.shortcuts import render, get_object_or_404, redirect
from .models import Alien
from .forms import AlienForm

def home(request):
    return render(request, "my_app/home.html")

def about(request):
    return render(request, "about.html")

def alien_list(request):
    aliens = Alien.objects.all()
    return render(request, "my_app/alien_list.html", {"aliens": aliens})

def alien_detail(request, pk):
    alien = get_object_or_404(Alien, pk=pk)
    return render(request, "my_app/alien_detail.html", {"alien": alien})

def alien_create(request):
    if request.method == "POST":
        form = AlienForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("alien_list")
    else:
        form = AlienForm()
    return render(request, "my_app/alien_form.html", {"form": form})

def alien_update(request, pk):
    alien = get_object_or_404(Alien, pk=pk)
    if request.method == "POST":
        form = AlienForm(request.POST, instance=alien)
        if form.is_valid():
            form.save()
            return redirect("alien_detail", pk=alien.pk)
    else:
        form = AlienForm(instance=alien)
    return render(request, "my_app/alien_form.html", {"form": form})

def alien_delete(request, pk):
    alien = get_object_or_404(Alien, pk=pk)
    if request.method == "POST":
        alien.delete()
        return redirect("alien_list")
    return render(request, "my_app/alien_confirm_delete.html", {"alien": alien})

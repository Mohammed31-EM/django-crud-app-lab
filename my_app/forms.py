from django import forms
from .models import Alien

class AlienForm(forms.ModelForm):
    class Meta:
        model = Alien
        fields = ['name', 'species', 'home_planet', 'power']

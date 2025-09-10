from django.db import models
from django.template.defaultfilters import slugify
from django.conf import settings
import os
from django.contrib.auth.models import User


class Alien(models.Model):
    name = models.CharField(max_length=100)        
    species = models.CharField(max_length=100)     
    home_planet = models.CharField(max_length=100) 
    power = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
                     

    def __str__(self):
        return self.name   

    def get_image_path(self):
        """
        Returns the path to the alien’s image in static/ if it exists,
        otherwise falls back to heatblast.svg.
        """
        filename = f"images/aliens/{slugify(self.name)}.svg"

        if hasattr(settings, "STATICFILES_DIRS") and settings.STATICFILES_DIRS:
            full_path = os.path.join(settings.STATICFILES_DIRS[0], filename)
        else:
            full_path = os.path.join(settings.BASE_DIR, "static", filename)

        return filename if os.path.exists(full_path) else "images/heatblast.svg"

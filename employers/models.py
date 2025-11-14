from django.db import models

# Create your models here.


class Employers(models.Model):
    name = models.CharField(max_length=55 , blank=False)
    occupation = models.CharField(max_length = 100 , blank=False)
    image = models.URLField(blank=False)
    
    
    class Meta:
        verbose_name_plural = "Employers"
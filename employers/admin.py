from django.contrib import admin

# Register your models here.
from .models import Employers


class emplyerAdmin(admin.ModelAdmin):
    list_display = ["name" ,"occupation" ,"image"]
    
    
admin.site.register(Employers , emplyerAdmin)
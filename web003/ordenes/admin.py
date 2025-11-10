from django.contrib import admin
from .models import Category,Client,Ot

# Register your models here.

admin.site.register(Client)
admin.site.register(Category)
admin.site.register(Ot)
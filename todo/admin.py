from django.contrib import admin
from .models import Todo

# Register your models here.

class Todoadmin(admin.ModelAdmin):
    list_display = ['task','user','is_completed']
    search_fields = ['task','user__username']

admin.site.register(Todo,Todoadmin)

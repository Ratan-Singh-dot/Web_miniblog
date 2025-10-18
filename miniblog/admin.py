from django.contrib import admin
from .models import PostContent
# Register your models here.

@admin.register(PostContent)
class PostContentAdmin(admin.ModelAdmin):
    list_display = ['id','title','des']

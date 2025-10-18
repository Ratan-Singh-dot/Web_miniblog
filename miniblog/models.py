from django.db import models

# Create your models here.

class PostContent(models.Model):
    title = models.CharField(max_length=100)
    des = models.TextField()
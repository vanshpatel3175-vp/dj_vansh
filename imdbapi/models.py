from pyexpat import model
from django.db import models


class StreamPlatform(models.Model):
    name = models.CharField(max_length=255)
    about = models.TextField(max_length=500)
    website = models.URLField(max_length=100)
    
    def __str__(self):
        return self.name
    
# Create your models here.
class Watchlist(models.Model):
    title = models.CharField(max_length=255)
    stroyline = models.TextField()
    platform = models.ForeignKey(StreamPlatform, on_delete=models.CASCADE,)    
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    
def __str__(self):
    return self.title
    
from django.db import models
from django.contrib.auth.models import User 

class task(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    description=models.TextField(blank=True,null=True)
    completed=models.BooleanField(default=False)
    created=models.DateTimeField(auto_now_add=True)

    def __str__(self):
                return f'{self.title}'


# Create your models here.

from django.db import models

# Create your models here.
class Todo(models.Model):
    Name = models.CharField(max_length=100)
    Roll_NO = models.IntegerField()
    UIN = models.IntegerField()


    def __str__(self):
            return f"{self.Name}"    
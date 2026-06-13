from django.db import models
from django.core.validators import MaxLengthValidator
from django.core.exceptions import ValidationError

class Task(models.Model):
    title = models.CharField(max_length=32, blank=False)
    description = models.CharField(max_length=128, blank=True, default='')

    def __str__(self):
        return f'{self.title}{' - '+self.description if self.description != '' else ''}'
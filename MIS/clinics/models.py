from django.db import models

# Create your models here.


class Clinic(models.Model):
    name = models.CharField("name", max_length=255)
    legal_address = models.TextField("legal address")
    physical_address = models.TextField('physical address')

    def __str__(self):
        return self.name

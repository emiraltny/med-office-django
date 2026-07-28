from django.db import models

class Medicine(models.Model):
    name = models.CharField(max_length=255)
    dosage = models.CharField(max_length=255)

    def __str__(self):
        return self.name

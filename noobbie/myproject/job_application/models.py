from django.db import models

class Application(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    position = models.CharField(max_length=100)
    experience = models.TextField()
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.name
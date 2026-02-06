from django.db import models

class Client(models.Model):
    title = models.CharField(max_length=100)
    date = models.DateField()
    filial = models.CharField(max_length=100)
    phone = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.title

from django.db import models

class Tur(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Mashina(models.Model):
    name = models.CharField(max_length=200)
    rasm = models.ImageField(upload_to="images/")
    tur = models.ForeignKey(Tur, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

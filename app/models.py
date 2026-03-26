from django.db import models

# Create your models here.
class MessageView(models.Model):
    name = models.CharField()
    phone = models.IntegerField()
    lesson = models.TextField()

    def __str__(self):
        return self.name


class ProductView(models.Model):
    image = models.ImageField()
    catalog = models.CharField()
    name = models.CharField()
    price = models.IntegerField()

    def __str__(self):
        return self.name


class BlogsView(models.Model):
    image = models.ImageField()
    name = models.CharField()
    text = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

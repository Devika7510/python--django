from django.db import models

# Create your models here.
class Freshshop(models.Model):
    name=models.CharField(max_length=50)
    description=models.TextField(max_length=50)
    price=models.DecimalField(max_digits=5,decimal_places=1)
    image=models.ImageField(upload_to="media")

class student(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()
    dob=models.DateField()

class Todo(models.Model):
    course=models.CharField(max_length=30)
    description=models.TextField()
    date=models.DateField()
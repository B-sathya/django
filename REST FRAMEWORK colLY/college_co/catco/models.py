from django.db import models

# Create your models here.

class Department(models.Model):
    name = models.CharField(max_length=120)
    def __str__(self):
        return self.name
    
class Course(models.Model):
    name = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
    

class Faculty(models.Model):
    name= models.CharField(max_length=100)
    email=models.EmailField
    designation = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
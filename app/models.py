from django.db import models

# Create your models here.
from django.core.validators import RegexValidator
class Student(models.Model):
    stname=models.CharField()
    stage=models.IntegerField()
    stemail=models.EmailField()
    stmob=models.CharField(max_length=10,validators=[RegexValidator(r'^[6-9]\d{9}$')])
    
    
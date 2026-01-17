from django.db import models


class Student(models.Model):
    full_name = models.CharField(max_length=100)
    university_id = models.CharField(max_length=9, unique=True)
    national_id = models.CharField(max_length=9)
    mobile = models.CharField(max_length=10)
    address = models.CharField(max_length=150)
    date_of_birth = models.DateField()
    image = models.ImageField(upload_to='students/')

    def __str__(self):
        return f"{self.full_name} ({self.university_id})"

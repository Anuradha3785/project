from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10, unique=True)
    joining_date = models.DateField()

    def __str__(self):
        return f"{self.name}"

    class Meta:
        db_table = "teaching"


class NonTeaching(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10, unique=True)
    joining_date = models.DateField()

    def __str__(self):
        return f"{self.name}"

    class Meta:
        db_table = "nonteaching"

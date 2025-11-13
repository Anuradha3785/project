from django.db import models #type: ignore
from django.core.exceptions import ValidationError #type: ignore
import re

# Validation function for names
def validate_name(value):
    if not re.match(r'^[A-Za-z\s]+$', value):
        raise ValidationError("Name must contain only letters and spaces — no numbers allowed.")

class Student(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100, validators=[validate_name])
    roll_no = models.CharField(max_length=5)
    hall_ticket_no = models.CharField(max_length=10, unique=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    def __str__(self):
        return f"{self.name} ({self.roll_no})"

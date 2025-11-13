from django import forms
from .models import Student
import re

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'roll_no', 'hall_ticket_no', 'gender']
        labels = {
            'name': 'Student Name',
            'roll_no': 'Roll No',
            'hall_ticket_no': 'Hall Ticket No',
            'gender': 'Gender',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter student name'}),
            'roll_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter 5-digit roll number'}),
            'hall_ticket_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter 10-digit hall ticket no'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
        }

    # Name validation — only alphabets and spaces
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not re.match(r'^[A-Za-z ]+$', name):
            raise forms.ValidationError("Name must contain only letters and spaces (no numbers).")
        return name

    # Roll number validation — exactly 5 digits
    def clean_roll_no(self):
        roll_no = self.cleaned_data.get('roll_no')
        if not re.match(r'^\d{5}$', roll_no):
            raise forms.ValidationError("Roll number must be exactly 5 digits.")
        return roll_no

    # Hall ticket no validation — exactly 10 digits
    def clean_hall_ticket_no(self):
        hall_ticket_no = self.cleaned_data.get('hall_ticket_no')
        if not re.match(r'^\d{10}$', hall_ticket_no):
            raise forms.ValidationError("Hall Ticket No must be exactly 10 digits.")
        return hall_ticket_no

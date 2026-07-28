from django import forms
from .models import Appointment, CalendarBlock
from django.contrib.auth import get_user_model

User = get_user_model()

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['patient_name', 'appointment_time', 'doctor']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter only users with 'doctor' role
        self.fields['doctor'].queryset = User.objects.filter(role='doctor')

class CalendarBlockForm(forms.ModelForm):
    class Meta:
        model = CalendarBlock
        fields = ['start_time', 'end_time']

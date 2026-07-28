from django import forms
from .models import PatientExamination
from django.contrib.auth import get_user_model

User = get_user_model()

class PatientExaminationForm(forms.ModelForm):
    class Meta:
        model = PatientExamination
        fields = ['patient_name', 'examination_date', 'doctor']
        widgets = {
            'examination_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter only users with 'doctor' role
        self.fields['doctor'].queryset = User.objects.filter(role='doctor')

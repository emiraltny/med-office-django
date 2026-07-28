from django.db import models
from django.contrib.auth import get_user_model

class PatientExamination(models.Model):
    patient_name = models.CharField(max_length=255)
    examination_date = models.DateTimeField()
    doctor = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.patient_name} - {self.examination_date}'

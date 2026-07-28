from django.db import models
from django.contrib.auth import get_user_model

class Appointment(models.Model):
    patient_name = models.CharField(max_length=255)
    appointment_time = models.DateTimeField()
    created_by = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='doctor_appointments')

    def __str__(self):
        return f'{self.patient_name} - {self.appointment_time}'

User = get_user_model()

class CalendarBlock(models.Model):
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calendar_blocks')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    def __str__(self):
        return f"{self.doctor.email} blocked from {self.start_time} to {self.end_time}"
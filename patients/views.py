from django.shortcuts import render, redirect
from .models import PatientExamination
from .forms import PatientExaminationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from accounts.decorators import role_required

@login_required
def patient_create(request):
    if request.method == 'POST':
        form = PatientExaminationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient record created successfully!")
            return redirect('patients:list')
    else:
        form = PatientExaminationForm()
    return render(request, 'patients/patient_create.html', {'form': form})

@login_required
def patient_list(request):
    if request.user.role == 'doctor':
        patients = PatientExamination.objects.all()
        return render(request, 'patients/patient_list.html', {'patients': patients})
    return redirect('secretary_dashboard')

@login_required
@role_required('doctor')
def patient_delete(request, pk):
    patient = get_object_or_404(PatientExamination, pk=pk)
    if request.method == 'POST':
        patient.delete()
        messages.success(request, "Patient record deleted successfully!")
        return redirect('patients:list')
    return render(request, 'patients/patient_confirm_delete.html', {'patient': patient})

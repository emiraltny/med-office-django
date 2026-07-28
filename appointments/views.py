from django.shortcuts import render, redirect
from .models import Appointment
from .forms import AppointmentForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CalendarBlockForm
from .models import CalendarBlock
from django.shortcuts import redirect, get_object_or_404
from accounts.decorators import role_required

@login_required
def create_appointment(request):
    if request.user.role == 'secretary':
        if request.method == 'POST':
            form = AppointmentForm(request.POST)
            if form.is_valid():
                appointment = form.save(commit=False)
                blocked_times = CalendarBlock.objects.filter(
                    doctor=appointment.doctor,
                    start_time__lte=appointment.appointment_time,
                    end_time__gte=appointment.appointment_time
                )
                if blocked_times.exists():
                    messages.error(request, "The selected time is blocked by the doctor.")
                else:
                    appointment = form.save(commit=False)
                    appointment.created_by = request.user
                    appointment.save()
                    messages.success(request, "Appointment created successfully!")
                    return redirect('appointments:list')
        else:
            form = AppointmentForm()
        return render(request, 'appointments/create_appointment.html', {'form': form})
    return redirect('login')

@login_required
def list_appointments(request):
    if request.user.role == 'secretary':
        appointments = Appointment.objects.filter(created_by=request.user)
        return render(request, 'appointments/list_appointments.html', {'appointments': appointments})
    return redirect('login')

@login_required
def cancel_appointment(request, pk):
    if request.user.role == 'secretary':
        appointment = Appointment.objects.get(pk=pk)
        appointment.delete()
        messages.success(request, "Appointment canceled successfully!")
        return redirect('appointments:list')
    return redirect('login')

@login_required
@role_required('doctor')
def block_calendar(request):
    if request.method == 'POST':
        form = CalendarBlockForm(request.POST)
        if form.is_valid():
            block = form.save(commit=False)
            block.doctor = request.user
            block.save()
            messages.success(request, "Time period successfully blocked!")
            return redirect('appointments:block_calendar')
    else:
        form = CalendarBlockForm()
    blocked_times = CalendarBlock.objects.filter(doctor=request.user)
    return render(request, 'appointments/block_calendar.html', {'form': form, 'blocked_times': blocked_times})

@login_required
@role_required('doctor')
def delete_blocked_time(request, block_id):
    block = get_object_or_404(CalendarBlock, id=block_id)
    block.delete()
    messages.success(request, "Blocked time deleted successfully.")
    return redirect('appointments:block_calendar')
from django.shortcuts import render, redirect
from .models import Medicine
from .forms import MedicineForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from accounts.decorators import role_required

@login_required
@role_required('doctor')
def medicine_create(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Medicine created successfully!")
            return redirect('medicines:list')
        else:
            messages.error(request, "There was an error creating the medicine.")
    else:
        form = MedicineForm()
    return render(request, 'medicines/medicine_create.html', {'form': form})

@login_required
@role_required('doctor')
def medicine_list(request):
    medicines = Medicine.objects.all()
    return render(request, 'medicines/medicine_list.html', {'medicines': medicines})

@login_required
@role_required('doctor')
def medicine_delete(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        medicine.delete()
        messages.success(request, "Medicine deleted successfully!")
        return redirect('medicines:list')
    return render(request, 'medicines/medicine_confirm_delete.html', {'medicine': medicine})

@login_required
@role_required('doctor')
def medicine_edit(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            messages.success(request, "Medicine updated successfully!")
            return redirect('medicines:list')
    else:
        form = MedicineForm(instance=medicine)
    return render(request, 'medicines/medicine_edit.html', {'form': form, 'medicine': medicine})
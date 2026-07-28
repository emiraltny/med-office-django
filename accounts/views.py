from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import CustomUserCreationForm, CustomUserEditForm
from .decorators import role_required
from .models import CustomUser
from django.contrib.auth.decorators import login_required
from .forms import EmailAuthenticationForm
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404


def login_view(request):
    if request.user.is_authenticated:
        if request.user.role == 'doctor':
            return redirect('doctor_dashboard')
        elif request.user.role == 'secretary':
            return redirect('secretary_dashboard')
    else:
        if request.method == 'POST':
            form = EmailAuthenticationForm(request, data=request.POST)
            if form.is_valid():
                user = form.get_user()
                login(request, user)
                if user.role == 'doctor':
                    return redirect('doctor_dashboard')
                elif user.role == 'secretary':
                    return redirect('secretary_dashboard')
            else:
                messages.success(request, "Email or password is incorrect!")
        else:
            form = EmailAuthenticationForm()
        return render(request, 'accounts/login.html', {'form': form})

@login_required
@role_required('doctor')
def user_list(request):
    doctors = CustomUser.objects.filter(role='doctor')
    secretaries = CustomUser.objects.filter(role='secretary')
    return render(request, 'accounts/user_list.html', {'doctors': doctors, 'secretaries': secretaries})

@login_required
@role_required('doctor')
def delete_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.delete()
    messages.success(request, 'Secretary deleted successfully!')
    return redirect('user_list')

@login_required
@role_required('doctor')
def edit_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    if request.method == 'POST':
        form = CustomUserEditForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Secretary updated successfully!')
            return redirect('user_list')
    else:
        form = CustomUserEditForm(instance=user)
    
    return render(request, 'accounts/edit_user.html', {'form': form})

@login_required
@role_required('doctor')
def register_view(request):
    if request.user.role == 'doctor':
        if request.method == 'POST':
            form = CustomUserCreationForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Secretary created!")
                return redirect('user_list')
        else:
            form = CustomUserCreationForm()
        return render(request, 'accounts/register.html', {'form': form})
    return redirect('login')

@login_required
@role_required('doctor')
def doctor_dashboard(request):
    return render(request, 'accounts/doctor_dashboard.html')

@login_required
@role_required('secretary')
def secretary_dashboard(request):
    return render(request, 'accounts/secretary_dashboard.html')

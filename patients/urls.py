from django.urls import path
from . import views

app_name = 'patients'

urlpatterns = [
    path('create/', views.patient_create, name='create'),
    path('', views.patient_list, name='list'),
    path('delete/<int:pk>/', views.patient_delete, name='delete'),
]
from django.urls import path
from . import views

app_name = 'medicines'

urlpatterns = [
    path('', views.medicine_list, name='list'),
    path('delete/<int:pk>/', views.medicine_delete, name='delete'),
    path('create/', views.medicine_create, name='create'),
    path('edit/<int:pk>/', views.medicine_edit, name='edit'),
]
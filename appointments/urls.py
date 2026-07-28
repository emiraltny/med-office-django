from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('create/', views.create_appointment, name='create_appointment'),
    path('list/', views.list_appointments, name='list'),
    path('cancel/<int:pk>/', views.cancel_appointment, name='cancel_appointment'),
    path('block_calendar/', views.block_calendar, name='block_calendar'),
    path('delete_block/<int:block_id>/', views.delete_blocked_time, name='delete_block'),
]

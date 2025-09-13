# analytics/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PatientViewSet, AppointmentViewSet, DoctorViewSet,
    daily_inflow, bed_occupancy, doctor_stats, daily_admissions
)

router = DefaultRouter()
router.register('patients', PatientViewSet, basename='patient')
router.register('appointments', AppointmentViewSet, basename='appointment')
router.register('doctors', DoctorViewSet, basename='doctor')   

urlpatterns = [
    path('', include(router.urls)),
    path('daily-inflow/', daily_inflow, name='daily-inflow'),
    path('bed-occupancy/', bed_occupancy, name='bed-occupancy'),
    path('doctor-stats/', doctor_stats, name='doctor-stats'),
    path('daily-admissions/', daily_admissions, name='daily-admissions'),
]

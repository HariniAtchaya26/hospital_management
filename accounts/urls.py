from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),

    # role-based dashboards
    path('admin-dashboard/', views.AdminDashboard.as_view(), name='admin_dashboard'),
    path('doctor-dashboard/', views.DoctorDashboard.as_view(), name='doctor_dashboard'),
    path('nurse-dashboard/', views.NurseDashboard.as_view(), name='nurse_dashboard'),
    path('patient-dashboard/', views.PatientDashboard.as_view(), name='patient_dashboard'),
]

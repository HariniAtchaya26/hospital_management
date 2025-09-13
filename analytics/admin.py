from django.contrib import admin
from .models import Patient, Doctor, Appointment, MedicalRecord, Bed, Admission, ActionLog, LoginHistory, LabResult, Prescription

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('user','dob','gender','created_at')

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('user','specialization')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient','doctor','start_time','end_time','status')

admin.site.register([MedicalRecord, Bed, Admission, ActionLog, LoginHistory, LabResult, Prescription])

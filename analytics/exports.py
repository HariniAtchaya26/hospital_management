import csv
from django.http import HttpResponse
import openpyxl
from .models import Appointment

# Export Appointments to CSV
def export_appointments_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="appointments.csv"'
    writer = csv.writer(response)
    writer.writerow(['Patient', 'Doctor', 'Start Time', 'End Time', 'Status'])

    for appt in Appointment.objects.all():
        writer.writerow([
            appt.patient.full_name,
            appt.doctor.full_name,
            appt.start_time,
            appt.end_time,
            appt.status
        ])

    return response


# Export Appointments to Excel
def export_appointments_xlsx(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Appointments"
    ws.append(['Patient', 'Doctor', 'Start Time', 'End Time', 'Status'])

    for appt in Appointment.objects.all():
        ws.append([
            appt.patient.full_name,
            appt.doctor.full_name,
            appt.start_time.strftime("%Y-%m-%d %H:%M"),
            appt.end_time.strftime("%Y-%m-%d %H:%M"),
            appt.status
        ])

    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response['Content-Disposition'] = 'attachment; filename="appointments.xlsx"'
    wb.save(response)
    return response


# Temporary placeholder for PDF (to avoid import errors)
def export_appointments_pdf(request):
    return HttpResponse("PDF export will be implemented later.")

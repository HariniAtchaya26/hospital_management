# analytics/views.py
from datetime import timedelta
from django.db.models import Count
from django.db.models.functions import TruncDate
from rest_framework import viewsets, permissions, serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Appointment, Patient, Doctor, Bed, Admission
from .serializers import AppointmentSerializer, PatientSerializer ,DoctorSerializer


# -----------------------
# CRUD ViewSets
# -----------------------

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # appointment overlap prevention
        start = serializer.validated_data['start_time']
        end = serializer.validated_data['end_time']
        doctor = serializer.validated_data['doctor']

        overlapping = Appointment.objects.filter(
            doctor=doctor, status__in=['scheduled']
        ).filter(
            start_time__lt=end,
            end_time__gt=start
        ).exists()

        if overlapping:
            raise serializers.ValidationError({
                "detail": "Doctor is not available in that time slot."
            })

        # attach creator
        obj = serializer.save(created_by=self.request.user)
        obj._action_user = self.request.user
        obj.save()


# -----------------------
# Analytics Endpoints
# -----------------------

# 1. Daily inflow of appointments (for Chart.js)
@api_view(['GET'])
def daily_inflow(request):
    qs = Appointment.objects.filter(start_time__date__isnull=False)
    start = request.GET.get('start')
    end = request.GET.get('end')

    if start:
        qs = qs.filter(start_time__date__gte=start)
    if end:
        qs = qs.filter(start_time__date__lte=end)

    data = qs.annotate(day=TruncDate('start_time')).values('day') \
             .annotate(count=Count('id')).order_by('day')

    labels = [d['day'].isoformat() for d in data]
    values = [d['count'] for d in data]

    return Response({'labels': labels, 'data': values})


# 2. Bed occupancy
@api_view(['GET'])
def bed_occupancy(request):
    total = Bed.objects.count()
    occupied = Bed.objects.filter(is_occupied=True).count()
    available = total - occupied
    return Response({"total": total, "occupied": occupied, "available": available})


# 3. Doctor-wise appointment stats
@api_view(['GET'])
def doctor_stats(request):
    data = Appointment.objects.values("doctor__user__username") \
             .annotate(total=Count("id")).order_by("-total")
    return Response(data)


# 4. Daily admissions count
@api_view(['GET'])
def daily_admissions(request):
    data = Admission.objects.annotate(day=TruncDate('admit_at')) \
             .values('day').annotate(count=Count('id')).order_by('day')
    labels = [d['day'].isoformat() for d in data]
    values = [d['count'] for d in data]
    return Response({"labels": labels, "data": values})


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]
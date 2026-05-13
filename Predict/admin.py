from django.contrib import admin
from .models import PatientPrediction

@admin.register(PatientPrediction)
class PatientPredictionAdmin(admin.ModelAdmin):
    list_display  = ('patient_name', 'age', 'gender', 'prediction', 'stroke_probability', 'created_at')
    list_filter   = ('prediction', 'gender', 'hypertension', 'heart_disease')
    search_fields = ('patient_name',)
    ordering      = ('-created_at',)

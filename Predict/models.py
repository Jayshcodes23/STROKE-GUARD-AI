from django.db import models

class PatientPrediction(models.Model):
    patient_name = models.CharField(max_length=100, blank=True, default='Anonymous')
    gender = models.CharField(max_length=10)
    age = models.FloatField()
    hypertension = models.IntegerField()
    heart_disease = models.IntegerField()
    ever_married = models.CharField(max_length=5)
    work_type = models.CharField(max_length=30)
    residence_type = models.CharField(max_length=10)
    avg_glucose_level = models.FloatField()
    bmi = models.FloatField()
    smoking_status = models.CharField(max_length=30)
    prediction = models.IntegerField()           # 0 or 1
    stroke_probability = models.FloatField()     # 0.0 – 1.0
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        result = "STROKE" if self.prediction == 1 else "No Stroke"
        return f"{self.patient_name} – {result} ({self.created_at.strftime('%d %b %Y')})"

    class Meta:
        ordering = ['-created_at']

import os
import joblib
import numpy as np
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import PatientPrediction

# ─── Load model once at startup ───────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'savedModels', 'model.joblib')

try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    model = None
    print(f"[WARNING] Could not load model: {e}")

# ─── Encoding maps (must match notebook's .cat.codes order) ───────────────────
GENDER_MAP       = {'Female': 0, 'Male': 1}
MARRIED_MAP      = {'No': 0, 'Yes': 1}
WORK_MAP         = {'Govt_job': 0, 'Never_worked': 1, 'Private': 2, 'Self-employed': 3, 'children': 4}
RESIDENCE_MAP    = {'Rural': 0, 'Urban': 1}
SMOKING_MAP      = {'Unknown': 0, 'formerly smoked': 1, 'never smoked': 2, 'smokes': 3}

THRESHOLD = 0.40   # same as notebook


def home(request):
    """Landing / hero page."""
    return render(request, 'home.html')


def predict(request):
    """Prediction form + result page."""
    if request.method == 'POST':
        try:
            patient_name      = request.POST.get('patient_name', 'Anonymous')
            gender            = request.POST['gender']
            age               = float(request.POST['age'])
            hypertension      = int(request.POST['hypertension'])
            heart_disease     = int(request.POST['heart_disease'])
            ever_married      = request.POST['ever_married']
            work_type         = request.POST['work_type']
            residence_type    = request.POST['Residence_type']
            avg_glucose_level = float(request.POST['avg_glucose_level'])
            bmi               = float(request.POST['bmi'])
            smoking_status    = request.POST['smoking_status']

            # Encode
            gender_enc     = GENDER_MAP[gender]
            married_enc    = MARRIED_MAP[ever_married]
            work_enc       = WORK_MAP[work_type]
            residence_enc  = RESIDENCE_MAP[residence_type]
            smoking_enc    = SMOKING_MAP[smoking_status]

            features = np.array([[
                gender_enc, age, hypertension, heart_disease,
                married_enc, work_enc, residence_enc,
                avg_glucose_level, bmi, smoking_enc
            ]])

            if model is None:
                return render(request, 'predict.html', {
                    'error': 'Model not loaded. Please retrain and restart the server.',
                    'form_data': request.POST,
                })

            prob         = float(model.predict_proba(features)[0][1])
            prediction   = 1 if prob > THRESHOLD else 0
            percent      = round(prob * 100, 1)
            risk_level   = 'High' if prob >= 0.6 else ('Moderate' if prob >= 0.35 else 'Low')

            # Save to DB
            record = PatientPrediction.objects.create(
                patient_name      = patient_name,
                gender            = gender,
                age               = age,
                hypertension      = hypertension,
                heart_disease     = heart_disease,
                ever_married      = ever_married,
                work_type         = work_type,
                residence_type    = residence_type,
                avg_glucose_level = avg_glucose_level,
                bmi               = bmi,
                smoking_status    = smoking_status,
                prediction        = prediction,
                stroke_probability= prob,
            )

            context = {
                'patient_name'      : patient_name,
                'prediction'        : prediction,
                'probability'       : percent,
                'risk_level'        : risk_level,
                'gender'            : gender,
                'age'               : age,
                'hypertension'      : hypertension,
                'heart_disease'     : heart_disease,
                'ever_married'      : ever_married,
                'work_type'         : work_type,
                'residence_type'    : residence_type,
                'avg_glucose_level' : avg_glucose_level,
                'bmi'               : bmi,
                'smoking_status'    : smoking_status,
                'record_id'         : record.id,
            }
            return render(request, 'result.html', context)

        except Exception as e:
            return render(request, 'predict.html', {
                'error': f'Error processing request: {str(e)}',
                'form_data': request.POST,
            })

    return render(request, 'predict.html')


def history(request):
    """View all past predictions."""
    records = PatientPrediction.objects.all()[:50]
    total      = PatientPrediction.objects.count()
    stroke_cnt = PatientPrediction.objects.filter(prediction=1).count()
    safe_cnt   = total - stroke_cnt
    context = {
        'records'   : records,
        'total'     : total,
        'stroke_cnt': stroke_cnt,
        'safe_cnt'  : safe_cnt,
    }
    return render(request, 'history.html', context)


def api_predict(request):
    """JSON API endpoint."""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)
    try:
        import json
        data = json.loads(request.body)

        features = np.array([[
            GENDER_MAP[data['gender']],
            float(data['age']),
            int(data['hypertension']),
            int(data['heart_disease']),
            MARRIED_MAP[data['ever_married']],
            WORK_MAP[data['work_type']],
            RESIDENCE_MAP[data['Residence_type']],
            float(data['avg_glucose_level']),
            float(data['bmi']),
            SMOKING_MAP[data['smoking_status']],
        ]])

        prob = float(model.predict_proba(features)[0][1])
        pred = 1 if prob > THRESHOLD else 0
        return JsonResponse({'prediction': pred, 'probability': round(prob, 4), 'stroke': bool(pred)})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

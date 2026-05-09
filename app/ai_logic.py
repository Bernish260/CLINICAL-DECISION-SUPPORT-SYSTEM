KEYWORD_MAP = {
    'diabetes': ['diabetes', 'blood sugar', 'hyperglycemia'],
    'hypertension': ['hypertension', 'high blood pressure', 'bp'],
    'asthma': ['asthma', 'wheezing', 'shortness of breath'],
    'arthritis': ['arthritis', 'joint pain', 'swollen joints'],
    'migraine': ['migraine', 'headache', 'head pain'],
    'pneumonia': ['pneumonia', 'lung infection', 'cough with phlegm'],
    'depression': ['depression', 'sadness', 'low mood'],
    'anemia': ['anemia', 'low iron', 'fatigue'],
    'flu': ['flu', 'influenza', 'viral fever'],
    'covid-19': ['covid', 'coronavirus', 'covid-19', 'sars-cov-2'],
    'heart disease': ['heart disease', 'cardiac', 'coronary', 'chest pain', 'heart attack']
}

EXPLANATIONS = {
    'diabetes': "Diabetes is a metabolic condition where the body has difficulty regulating blood sugar levels.",
    'hypertension': "Hypertension means consistently high blood pressure, which can strain the heart and arteries.",
    'asthma': "Asthma is a chronic respiratory condition that causes airway inflammation and difficulty breathing.",
    'arthritis': "Arthritis refers to joint inflammation that often causes pain, stiffness, and reduced mobility.",
    'migraine': "Migraine is a neurological condition characterized by intense, recurring headaches.",
    'pneumonia': "Pneumonia is an infection in the lungs that can cause cough, fever, and trouble breathing.",
    'depression': "Depression is a mood disorder that affects emotions, energy, and motivation.",
    'anemia': "Anemia occurs when the body lacks enough healthy red blood cells to carry oxygen.",
    'flu': "Flu is an infectious respiratory illness caused by influenza viruses.",
    'covid-19': "COVID-19 is a viral respiratory illness caused by the SARS-CoV-2 virus.",
    'heart disease': "Heart disease involves the heart or blood vessels and can cause chest pain, fatigue, and shortness of breath."
}

TREATMENT_OPTIONS = {
    'diabetes': [
        {'name': 'Metformin Therapy', 'description': 'Oral medication to improve insulin sensitivity and lower blood sugar.', 'duration_days': 60, 'duration_months': 2.0, 'risks': 'Gastrointestinal side effects may occur.', 'risk_level': 'Medium'},
        {'name': 'Insulin Therapy', 'description': 'Insulin injections to regulate glucose levels.', 'duration_days': 90, 'duration_months': 3.0, 'risks': 'Hypoglycemia if dosage is not monitored.', 'risk_level': 'High'},
        {'name': 'Lifestyle Intervention', 'description': 'Diet and exercise to support long-term sugar control.', 'duration_days': 120, 'duration_months': 4.0, 'risks': 'Requires consistent effort.', 'risk_level': 'Low'}
    ],
    'hypertension': [
        {'name': 'ACE Inhibitors', 'description': 'Medication to relax blood vessels and lower pressure.', 'duration_days': 45, 'duration_months': 1.5, 'risks': 'Cough and kidney effects.', 'risk_level': 'Medium'},
        {'name': 'Beta Blockers', 'description': 'Reduces heart rate and lowers blood pressure.', 'duration_days': 45, 'duration_months': 1.5, 'risks': 'Fatigue and cold hands.', 'risk_level': 'Medium'},
        {'name': 'Low-Sodium Diet', 'description': 'Dietary approach to reduce blood pressure naturally.', 'duration_days': 75, 'duration_months': 2.5, 'risks': 'Requires dietary discipline.', 'risk_level': 'Low'}
    ],
    'asthma': [
        {'name': 'Inhaled Steroids', 'description': 'Reduces airway inflammation.', 'duration_days': 30, 'duration_months': 1.0, 'risks': 'Throat irritation.', 'risk_level': 'Low'},
        {'name': 'Bronchodilators', 'description': 'Provides quick relief during asthma episodes.', 'duration_days': 7, 'duration_months': 0.2, 'risks': 'Tremor or rapid heartbeat.', 'risk_level': 'Medium'},
        {'name': 'Trigger Avoidance', 'description': 'Removing environmental triggers such as pollen or smoke.', 'duration_days': 60, 'duration_months': 2.0, 'risks': 'Needs careful monitoring.', 'risk_level': 'Low'}
    ],
    'arthritis': [
        {'name': 'NSAIDs', 'description': 'Pain relief and reduced inflammation.', 'duration_days': 21, 'duration_months': 0.7, 'risks': 'Stomach upset or kidney strain.', 'risk_level': 'Medium'},
        {'name': 'Physical Therapy', 'description': 'Exercises to improve joint strength and mobility.', 'duration_days': 42, 'duration_months': 1.4, 'risks': 'Temporary discomfort.', 'risk_level': 'Low'},
        {'name': 'Joint Support', 'description': 'Supportive care with bracing and gentle movement.', 'duration_days': 60, 'duration_months': 2.0, 'risks': 'Ongoing management may be needed.', 'risk_level': 'Low'}
    ],
    'migraine': [
        {'name': 'Acute Migraine Therapy', 'description': 'Medication to reduce headache intensity.', 'duration_days': 7, 'duration_months': 0.2, 'risks': 'Nausea or dizziness.', 'risk_level': 'Medium'},
        {'name': 'Preventive Medication', 'description': 'Daily treatment to lower episode frequency.', 'duration_days': 60, 'duration_months': 2.0, 'risks': 'Potential medication side effects.', 'risk_level': 'Medium'},
        {'name': 'Lifestyle Management', 'description': 'Stress reduction, sleep regularity, and hydration.', 'duration_days': 45, 'duration_months': 1.5, 'risks': 'Needs consistent habits.', 'risk_level': 'Low'}
    ],
    'pneumonia': [
        {'name': 'Antibiotic Therapy', 'description': 'Treats bacterial pneumonia directly.', 'duration_days': 14, 'duration_months': 0.5, 'risks': 'Digestive upset and resistance risk.', 'risk_level': 'High'},
        {'name': 'Antiviral Support', 'description': 'Used when the cause is viral.', 'duration_days': 10, 'duration_months': 0.3, 'risks': 'Limited effectiveness in some cases.', 'risk_level': 'Medium'},
        {'name': 'Supportive Care', 'description': 'Rest, hydration, and respiratory support.', 'duration_days': 21, 'duration_months': 0.7, 'risks': 'Requires monitoring for complications.', 'risk_level': 'Medium'}
    ],
    'depression': [
        {'name': 'SSRI Therapy', 'description': 'Medication to balance mood-regulating chemicals.', 'duration_days': 90, 'duration_months': 3.0, 'risks': 'Nausea, insomnia, sexual side effects.', 'risk_level': 'Medium'},
        {'name': 'Cognitive Therapy', 'description': 'Talk therapy to address thought patterns.', 'duration_days': 120, 'duration_months': 4.0, 'risks': 'Emotional discomfort at first.', 'risk_level': 'Low'},
        {'name': 'Lifestyle Support', 'description': 'Exercise, diet, and routine improvements.', 'duration_days': 60, 'duration_months': 2.0, 'risks': 'Needs sustained effort.', 'risk_level': 'Low'}
    ],
    'anemia': [
        {'name': 'Iron Supplements', 'description': 'Supports red blood cell production.', 'duration_days': 56, 'duration_months': 1.9, 'risks': 'Stomach upset or constipation.', 'risk_level': 'Medium'},
        {'name': 'Vitamin B12 Therapy', 'description': 'Helps in B12 deficiency cases.', 'duration_days': 75, 'duration_months': 2.5, 'risks': 'Injection discomfort.', 'risk_level': 'Low'},
        {'name': 'Dietary Optimization', 'description': 'Increase nutritious foods rich in iron.', 'duration_days': 60, 'duration_months': 2.0, 'risks': 'Requires adherence.', 'risk_level': 'Low'}
    ],
    'flu': [
        {'name': 'Antiviral Medication', 'description': 'May shorten illness duration.', 'duration_days': 7, 'duration_months': 0.2, 'risks': 'Nausea, fatigue.', 'risk_level': 'Low'},
        {'name': 'Rest and Hydration', 'description': 'Supports immune recovery naturally.', 'duration_days': 10, 'duration_months': 0.3, 'risks': 'May prolong recovery if not strict.', 'risk_level': 'Low'},
        {'name': 'Symptom Relief', 'description': 'Manage fever and cough with safe medications.', 'duration_days': 8, 'duration_months': 0.3, 'risks': 'Medication overuse.', 'risk_level': 'Medium'}
    ],
    'covid-19': [
        {'name': 'Antiviral Support', 'description': 'Drugs to reduce viral activity.', 'duration_days': 12, 'duration_months': 0.4, 'risks': 'Side effects vary.', 'risk_level': 'Medium'},
        {'name': 'Monoclonal Antibodies', 'description': 'Specialized therapy for high-risk cases.', 'duration_days': 14, 'duration_months': 0.5, 'risks': 'Allergic reactions.', 'risk_level': 'High'},
        {'name': 'Supportive Home Care', 'description': 'Rest, fluids, and symptom monitoring.', 'duration_days': 18, 'duration_months': 0.6, 'risks': 'Watch for complications.', 'risk_level': 'Medium'}
    ],
    'heart disease': [
        {'name': 'Cardiac Medication', 'description': 'Supports heart function and blood flow.', 'duration_days': 120, 'duration_months': 4.0, 'risks': 'Dizziness, low blood pressure.', 'risk_level': 'High'},
        {'name': 'Lifestyle Therapy', 'description': 'Heart-healthy diet, exercise, and stress reduction.', 'duration_days': 90, 'duration_months': 3.0, 'risks': 'Requires consistent effort.', 'risk_level': 'Low'},
        {'name': 'Cardiac Review', 'description': 'Consultation for imaging and possible intervention.', 'duration_days': 30, 'duration_months': 1.0, 'risks': 'Possible procedure-related issues.', 'risk_level': 'High'}
    ]
}

DEFAULT_OPTIONS = [
    {'name': 'Symptom Management', 'description': 'Manage symptoms while assessing the condition further.', 'duration_days': 10, 'duration_months': 0.3, 'risks': 'May require follow-up investigations.', 'risk_level': 'Medium'},
    {'name': 'Diagnostic Review', 'description': 'Re-evaluate diagnosis and adjust care accordingly.', 'duration_days': 14, 'duration_months': 0.5, 'risks': 'Possible delay in final treatment plan.', 'risk_level': 'Medium'},
    {'name': 'Supportive Care', 'description': 'Rest, hydration, and supportive monitoring.', 'duration_days': 12, 'duration_months': 0.4, 'risks': 'May not fully resolve underlying illness.', 'risk_level': 'Low'}
]


def enrich_option(option):
    enriched = dict(option)
    if 'duration_days' not in enriched:
        enriched['duration_days'] = 21
    if 'duration_months' not in enriched:
        enriched['duration_months'] = round(enriched['duration_days'] / 30, 1)
    if 'risk_level' not in enriched:
        enriched['risk_level'] = 'Medium'
    enriched['recovery_time'] = f"{enriched['duration_days']} days (~{enriched['duration_months']} months)"
    return enriched


def detect_condition_key(diagnosis, symptoms):
    normalized = diagnosis.strip().lower()
    symptom_text = ' '.join(symptoms).lower()
    combined_text = f"{normalized} {symptom_text}".strip()

    if combined_text:
        best_key = None
        best_score = 0
        for key, terms in KEYWORD_MAP.items():
            score = sum(1 for term in terms if term in combined_text)
            if score > best_score:
                best_key = key
                best_score = score
        if best_key:
            return best_key
    return normalized or 'general illness'


def compute_severity(symptoms, history, duration):
    text = ' '.join(symptoms) + ' ' + history + ' ' + duration
    severity_keywords = ['severe', 'urgent', 'chest pain', 'shortness of breath', 'heavy', 'unconscious', 'bleeding', 'persistent', 'high fever']
    count = sum(1 for keyword in severity_keywords if keyword in text)
    if count >= 3:
        return 'Severe', 3
    if count == 2:
        return 'Moderate', 2
    return 'Mild', 1


def analyze_patient_data(data):
    age = data['age']
    symptoms = [s.strip().lower() for s in data['symptoms'].split(',') if s.strip()]
    disease = detect_condition_key(data.get('diagnosed_disease', ''), symptoms)
    history = data.get('medical_history', '').lower()
    previous_treatments = data.get('previous_treatments', '').lower()
    allergies = data.get('allergies', '').lower()
    duration = data.get('duration', '').lower()
    blood_pressure = data.get('blood_pressure', '') or ''
    heart_rate = data.get('heart_rate')

    explanation = EXPLANATIONS.get(
        disease,
        f"{data.get('diagnosed_disease', '') or 'The reported condition'} is a medical condition requiring professional evaluation and a personalized treatment plan."
    )
    severity_label, severity_score = compute_severity(symptoms, history, duration)
    if blood_pressure and ('140/' in blood_pressure or '150/' in blood_pressure or '160/' in blood_pressure):
        severity_label, severity_score = 'Moderate', max(severity_score, 2)
    if heart_rate and heart_rate >= 120:
        severity_label, severity_score = 'Severe', 3

    age_factor = 2 if age > 65 else 1
    chronic_factor = 1 if 'chronic' in history or 'long-term' in history else 0

    options = [enrich_option(opt) for opt in TREATMENT_OPTIONS.get(disease, DEFAULT_OPTIONS)]
    selected = options[0]

    if allergies:
        safe_options = [opt for opt in options if 'antibiotic' not in opt['name'].lower() and 'allergy' not in opt['risks'].lower()]
        if safe_options:
            selected = safe_options[0]

    if severity_label == 'Severe' or chronic_factor == 1:
        preferred = [opt for opt in options if 'therapy' in opt['name'].lower() or 'medication' in opt['name'].lower()]
        if preferred:
            selected = preferred[0]

    if age > 65:
        lifestyle = [opt for opt in options if 'lifestyle' in opt['name'].lower() or 'support' in opt['name'].lower()]
        if lifestyle:
            selected = lifestyle[0]
    elif age < 18:
        selected = options[-1]

    if 'diet' in previous_treatments or 'exercise' in previous_treatments:
        alternate = [opt for opt in options if opt['name'] != selected['name']]
        if alternate:
            selected = alternate[0]

    possible_risks = [
        "Medication side effects such as nausea, fatigue, or dizziness",
        "Delayed recovery if treatment adherence is poor",
        "Condition worsening requiring escalation of care",
        "Drug interactions with existing medicines",
        "Need for follow-up diagnostics if symptoms persist"
    ]
    if allergies:
        possible_risks.append("Allergic reactions to selected medications")
    if age > 65:
        possible_risks.append("Higher risk of complications due to age-related fragility")
    if severity_label == 'Severe':
        possible_risks.append("Hospital admission may be required if response is inadequate")

    justification = (
        f"Based on the patient's age ({age}), severity ({severity_label}), diagnosis pattern, and medical history, "
        f"{selected['name']} is the most suitable first-line treatment for this case."
    )

    risks_impacts = (
        f"Potential risks include {selected['risks']}. "
        f"With the given history and allergies, close monitoring is advised."
    )

    precautions = (
        "Follow the care plan closely, report any side effects quickly, "
        "maintain a balanced diet, and attend follow-up visits regularly."
    )

    timeline = [
        max(10, min(100, 20 + (2 - severity_score) * 5 - age_factor * 2 + i * 10))
        for i in range(6)
    ]
    symptom_reduction = [max(5, 95 - value) for value in timeline]
    risk_curve = [max(5, min(95, 80 - (value // 2) - (5 if severity_label == 'Mild' else 0))) for value in timeline]

    return {
        'condition': disease.title(),
        'entered_condition': data.get('diagnosed_disease', ''),
        'explanation': explanation,
        'severity': severity_label,
        'treatment_options': options,
        'best_treatment': selected,
        'justification': justification,
        'risks_impacts': risks_impacts,
        'possible_risks': possible_risks,
        'precautions': precautions,
        'recovery_labels': ['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Month 2', 'Month 3'],
        'recovery_timeline': timeline,
        'symptom_reduction_timeline': symptom_reduction,
        'risk_timeline': risk_curve
    }

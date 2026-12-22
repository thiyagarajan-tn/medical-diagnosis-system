RULES = {
    'Common Cold': {'cough', 'sneezing', 'runny nose', 'sore throat'},
    'Flu': {'fever', 'cough', 'body pain', 'tiredness'},
    'Migraine': {'headache', 'nausea', 'light sensitivity'},
    'Food Poisoning': {'vomiting', 'stomach pain', 'diarrhea'},
}
def diagnose(symptoms_text):
    symptoms = {s.strip().lower() for s in symptoms_text.split(',') if s.strip()}
    best, score = 'General check-up recommended', 0
    for disease, known in RULES.items():
        match = len(symptoms & known)
        if match > score:
            best, score = disease, match
    return best

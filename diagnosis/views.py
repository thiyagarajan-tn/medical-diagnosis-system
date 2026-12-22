from django.shortcuts import render, redirect
from .models import Patient
from .engine import diagnose
def home(request):
    patients = Patient.objects.order_by('-created_at')
    return render(request, 'home.html', {'patients': patients})
def add_patient(request):
    if request.method == 'POST':
        symptoms = request.POST.get('symptoms', '')
        Patient.objects.create(name=request.POST.get('name',''), age=request.POST.get('age') or 0, gender=request.POST.get('gender',''), symptoms=symptoms, diagnosis=diagnose(symptoms))
        return redirect('home')
    return render(request, 'add_patient.html')

from django import forms
from .models import Job, Application, Candidate

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'location', 'salary']

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['resume']

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['resume', 'cover_letter']

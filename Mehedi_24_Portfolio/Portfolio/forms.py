from django import forms
from Portfolio.models import *

class UserDetailsForm(forms.ModelForm):
    class Meta:
        model = UserDetailsModel
        fields = '__all__'
        exclude = ['user']
        
class WorkexperienceForm(forms.ModelForm):
    class Meta:
        model = WorkexperienceModel
        fields = '__all__'
        exclude = ['user']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type' : 'date'}),
        }
class EducationalForm(forms.ModelForm):
    class Meta:
        model = EducationalModel
        fields = '__all__'
        exclude = ['user']
        
        
        
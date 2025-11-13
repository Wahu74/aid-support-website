from django import forms
from .models import AidRequest, Resource

class AidRequestForm(forms.ModelForm):
    class Meta:
        model = AidRequest
        fields = ['title', 'description', 'urgency', 'location']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
    
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title) < 5:
            raise forms.ValidationError("Title must be at least 5 characters long.")
        return title

class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = ['name', 'category', 'description', 'quantity_available', 'location', 'contact_info']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
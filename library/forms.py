from django import forms
from .models import Material, Review, Subject


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['subject', 'title', 'author', 'description', 'file_link', 'is_available']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['student_name', 'text', 'rating']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3}),
        }

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
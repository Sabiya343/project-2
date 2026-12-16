from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Task


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('title', 'description', 'due_date', 'completed')
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g. Plan the week'}),
            'description': forms.Textarea(
                attrs={'rows': 4, 'placeholder': 'Add details or notes (optional)'}
            ),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }

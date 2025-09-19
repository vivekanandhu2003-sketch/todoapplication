from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import task

class SignUpForm(UserCreationForm):
    email=forms.EmailField(required=2)

    class Meta:
        model=User
        fields=['username','email','password1','password2']

class taskform(forms.ModelForm):
    class Meta:
        model=task
        fields=['title','description','completed']

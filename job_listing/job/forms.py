from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Job
from django.contrib.auth.models import User

class SignForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1','password2', 'email', 'first_name', 'last_name')

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ('company_name', 'job_role','salary')





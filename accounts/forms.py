from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    # Eredita ed estende UserCreationForm
    email = forms.EmailField(required=True)  
    # Va aggiunta perché UserCreationForm definisce solo username, password1 e password2

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm,UsernameField
from django.contrib.auth.models import User
from .models import PostContent
from django.utils.translation import gettext,gettext_lazy as _

class SignUpform(UserCreationForm):
    password1 = forms.CharField(label='Password',widget=forms.PasswordInput())
    password2 = forms.CharField(label='Confirm Password(again)',widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ['username','first_name','last_name','email']
        Labels = {'first_name':'First Name','last_name':'Last Name','email':'Email'}

class LoginForm(AuthenticationForm): 
    username = UsernameField()
    password = forms.CharField(label=_("Password"),strip=False,widget=forms.PasswordInput(attrs={'autocomplete':'current-password'}))

class Postform(forms.ModelForm):
    class Meta:
        model = PostContent
        fields = ['title','des']
        widgets = {'title':forms.TextInput(attrs={'class':'title-dot'}),'des':forms.Textarea(attrs={'class':'des-dot'})}
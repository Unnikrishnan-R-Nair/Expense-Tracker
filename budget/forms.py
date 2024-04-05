from django import forms

from budget.models import Transaction

from django.contrib.auth.models import User

from django.contrib.auth.forms import UserCreationForm




class TransactionForm(forms.ModelForm):

    

    class Meta:

        model = Transaction 

        #fields = '__all__'

        exclude = ('created_date', 'user_object')  # since we need to avoid this field


        widgets = {
            
            'title': forms.TextInput(attrs={'class': 'form-control'}),

            'type':forms.Select(attrs={'class': 'form-select'}),

            'category':forms.Select(attrs={'class': 'form-select'}),

            'amount':forms.NumberInput(attrs={'class': 'form-control'}),

        }


class RegistrationForm(UserCreationForm):

    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}), label="Password")
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}), label="Confirm Password")

    class Meta:

        model = User

        fields = ['username', 'email', 'password1', 'password2']

        widgets = {

            'username' : forms.TextInput(attrs={'class': 'form-control'}),
            'email' : forms.EmailInput(attrs={'class': 'form-control'}),
                 
        }



class LoginForm(forms.Form):

    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))

    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))




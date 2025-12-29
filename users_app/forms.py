from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserRegistrationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'postnom', 'email', 'date_naissance', 'sexe', 'promotion', 'photo')
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'sexe': forms.Select(attrs={'class': 'form-select'}),
            #'photo': forms.ImageField(attrs={}),
            'promotion': forms.Select(attrs={'class': 'form-select'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'postnom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Postnom'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }
        
    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
        return user


class UserUpdateForm(forms.ModelForm):
    """
    Formulaire pour la mise à jour du profil utilisateur.
    """
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'postnom', 'email', 'photo', 'promotion')
        widgets = {
            'promotion': forms.Select(attrs={'class': 'form-select'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'postnom': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

class AdminValidationForm(forms.Form):
    """
    Petit formulaire simple pour valider le code secret lors de l'inscription d'un dirigeant.
    """
    is_dirigeant = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}))
    type_dirigeant = forms.ChoiceField(choices=User.TYPE_DIRIGEANT_CHOICES, required=False, widget=forms.Select(attrs={'class': 'form-select'}))
    admin_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Code Secret'}), required=False)
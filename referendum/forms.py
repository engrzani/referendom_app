from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Voter, Referendum, ReferendumOption
from datetime import date


class VoterRegistrationForm(forms.ModelForm):
    """Form for voter registration"""
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email address (Login ID)'})
    )
    full_name = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'})
    )
    date_of_birth = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'placeholder': 'Date of Birth'})
    )
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )
    confirm_password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'})
    )
    scc = forms.CharField(
        max_length=10,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Shangri-La Citizen Code (SCC)', 'id': 'scc-input'})
    )
    
    class Meta:
        model = Voter
        fields = ['full_name', 'date_of_birth', 'scc']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email address is already registered.")
        return email
    
    def clean_scc(self):
        from .models import ShangriLaCitizenCode
        scc = self.cleaned_data.get('scc').upper()
        
        # Check if SCC exists in database
        try:
            scc_obj = ShangriLaCitizenCode.objects.get(code=scc)
        except ShangriLaCitizenCode.DoesNotExist:
            raise forms.ValidationError("Invalid Shangri-La Citizen Code. This code does not exist in our records.")
        
        # Check if SCC is already used
        if scc_obj.is_used:
            raise forms.ValidationError("This Shangri-La Citizen Code has already been used for registration.")
        
        return scc
    
    def clean_date_of_birth(self):
        dob = self.cleaned_data.get('date_of_birth')
        if dob:
            today = date.today()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            if age < 18:
                raise forms.ValidationError("You must be 18 years or older to register.")
        return dob
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError("Passwords do not match.")
        
        return cleaned_data


class VoterLoginForm(forms.Form):
    """Form for voter login"""
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email address', 'id': 'email-input'})
    )
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )
    remember_me = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )


class ECLoginForm(forms.Form):
    """Form for Election Commission login"""
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'EC Email'})
    )
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )


class ReferendumForm(forms.ModelForm):
    """Form for creating/editing referendums"""
    title = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Referendum Title'})
    )
    description = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Referendum Description'})
    )
    
    class Meta:
        model = Referendum
        fields = ['title', 'description']


class ReferendumOptionForm(forms.ModelForm):
    """Form for referendum options"""
    option_text = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Option text'})
    )
    
    class Meta:
        model = ReferendumOption
        fields = ['option_text']

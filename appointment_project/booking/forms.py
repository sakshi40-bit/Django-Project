from django import forms

class AppointmentForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100)
    email = forms.EmailField(label='Email')
    date = forms.DateField(label='Date')
from django import forms


class SubsriptionForm(forms.Form):
    email = forms.CharField(label="Email", max_length=200)
    city = forms.CharField(label="City", max_length=100)
    frequency = ...
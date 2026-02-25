from django import forms
from .models import Flight , CheckIn,Passenger

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ['flight_number', 'destination', 'departure_time']

class CheckInForm(forms.ModelForm):
    class Meta:
        model = CheckIn
        fields = ['flight', 'passenger']

class PassengerForm(forms.ModelForm):
    class Meta:
        model = Passenger
        fields = ['first_name', 'last_name', 'passport_number']

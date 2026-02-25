from django.db import models
import random
import string
from django.utils import timezone

class Flight(models.Model):
    flight_number = models.CharField(max_length=10, unique=True)
    destination = models.CharField(max_length=100)
    departure_time = models.DateTimeField()
    
    def __str__(self):
        return f"{self.flight_number} to {self.destination}"
    
class Passenger(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    passport_number = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.passport_number})"
    
class CheckIn(models.Model):
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)
    passenger = models.ForeignKey(Passenger, on_delete=models.CASCADE)
    seat_number = models.CharField(max_length=5, blank=True)
    checkin_time = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        if not self.seat_number:
            self.seat_number = self.generate_seat_number()
        super().save(*args, **kwargs)

    def generate_seat_number(self):
        row = random.randint(1, 30)
        seat = random.choice(string.ascii_uppercase[:6])  # A-F
        return f"{seat}{row}"

    def __str__(self):
        return f"{self.passenger} checked in to {self.flight} - Seat {self.seat_number}"
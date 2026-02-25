from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from .models import Flight, Passenger, CheckIn
from .forms import FlightForm ,CheckInForm,PassengerForm
from django.utils import timezone

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, Vasu!")

def flight_list(request):
    flights = Flight.objects.all()
    return render(request, 'airport/flight_list.html', {'flights': flights})


def flight_create(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flight_list')
    else:
        form = FlightForm()
    return render(request, 'airport/flight_form.html', {'form': form})

def flight_edit(request, pk):
    flight = get_object_or_404(Flight, pk=pk)
    if request.method == 'POST':
        form = FlightForm(request.POST, instance=flight)
        if form.is_valid():
            form.save()
            return redirect('flight_list')
    else:
        form = FlightForm(instance=flight)
    return render(request, 'airport/flight_form.html', {'form': form})

def flight_delete(request, pk):
    flight = get_object_or_404(Flight, pk=pk)
    if request.method == 'POST':
        flight.delete()
        return redirect('flight_list')
    return render(request, 'airport/flight_confirm_delete.html', {'flight': flight})


def checkin_create(request):
    form = CheckInForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('checkin_list')
    return render(request, 'checkIn/checkin_form.html', {'form': form})

def checkin_list(request):
    checkins = CheckIn.objects.select_related('passenger', 'flight')
    return render(request, 'checkIn/checkin_list.html', {'checkins': checkins})

def passenger_list_per_flight(request, flight_id):
    flight = Flight.objects.get(id=flight_id)
    checkins = CheckIn.objects.filter(flight=flight).select_related('passenger')
    return render(request, 'checkIn/flight_passenger_list.html', {
        'flight': flight,
        'checkins': checkins
    })

def upcoming_flights(request):
    flights = Flight.objects.filter(departure_time__gte=timezone.now()).order_by('departure_time')
    return render(request, 'checkIn/upcoming_flights.html', {'flights': flights})


def passenger_list(request):
    passengers = Passenger.objects.all()
    return render(request, 'Passanger/passenger_list.html', {'passengers': passengers})

def passenger_add(request):
    form = PassengerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('passenger_list')
    return render(request, 'Passanger/passenger_form.html', {'form': form, 'action': 'Add'})

def passenger_edit(request, pk):
    passenger = get_object_or_404(Passenger, pk=pk)
    form = PassengerForm(request.POST or None, instance=passenger)
    if form.is_valid():
        form.save()
        return redirect('passenger_list')
    return render(request, 'Passanger/passenger_form.html', {'form': form, 'action': 'Edit'})

def passenger_delete(request, pk):
    passenger = get_object_or_404(Passenger, pk=pk)
    if request.method == 'POST':
        passenger.delete()
        return redirect('passenger_list')
    return render(request, 'Passanger/passenger_confirm_delete.html', {'passenger': passenger})
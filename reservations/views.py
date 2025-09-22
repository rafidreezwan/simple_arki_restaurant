
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ReservationForm

def reserve(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reservation submitted! We will confirm shortly.')
            return redirect('reserve')
    else:
        form = ReservationForm()
    return render(request, 'reservations/reserve.html', {'form': form})

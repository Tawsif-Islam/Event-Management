from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Event, Category, Participant
from .forms import EventForm, CategoryForm, ParticipantForm
from django.db.models import Count
from django.db.models import Prefetch
from datetime import date

def event_list(request):
    search_query = request.GET.get('search', '')
    events = Event.objects.filter(name__icontains=search_query).select_related('category')
    return render(request, 'events/event_list.html', {'events': events, 'search_query': search_query})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, 'events/event_detail.html', {'event': event})

def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm()
    return render(request, 'events/event_form.html', {'form': form})

def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('event_detail', pk=event.pk)
    else:
        form = EventForm(instance=event)
    return render(request, 'events/event_form.html', {'form': form})

def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        event.delete()
        return redirect('event_list')
    return render(request, 'events/event_confirm_delete.html', {'event': event})

def dashboard(request):
    events_today = Event.objects.filter(date=date.today()).prefetch_related('participants')
    total_events = Event.objects.count()
    total_participants = Participant.objects.aggregate(total=Count('events'))['total']
    return render(request, 'events/dashboard.html', {
        'events_today': events_today,
        'total_events': total_events,
        'total_participants': total_participants,
    })

def event_search(request):
    query = request.GET.get('q', '')
    events = Event.objects.select_related('category').prefetch_related('participant_set')
    if query:
        events = events.filter(
            name__icontains=query
        ) | events.filter(
            location__icontains=query
        )
    return render(request, 'events/event_list.html', {'events': events, 'search_query': query})
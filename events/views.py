from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Event, Participant
from .forms import ParticipantForm

def register_participant(request):
    if request.method == 'POST':
        form = ParticipantForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration completed successfully! Your spot has been reserved.")
            return redirect('participants_list')
    else:
        form = ParticipantForm()
    
    context = {
        'form': form,
        'total_events': Event.objects.count(),
        'total_participants': Participant.objects.count(),
    }
    return render(request, 'events/register.html', context)

def participants_list(request):
    query = request.GET.get('q', '')
    participants = Participant.objects.select_related('event').all().order_by('-registered_at')
    if query:
        participants = participants.filter(
            Q(full_name__icontains=query) |
            Q(email__icontains=query) |
            Q(event__title__icontains=query)
        )
    context = {
        'participants': participants,
        'query': query,
        'total_participants': Participant.objects.count(),
    }
    return render(request, 'events/participants.html', context)
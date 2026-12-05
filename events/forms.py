from django import forms
from .models import Participant

class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ['full_name', 'email', 'phone', 'event']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Enter your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'name@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+252 63 XXXXXXX'}),
            'event': forms.Select(),
        }

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        event = cleaned_data.get('event')
        if email and event:
            if Participant.objects.filter(email=email, event=event).exists():
                raise forms.ValidationError("This email is already registered for the selected event.")
        return cleaned_data
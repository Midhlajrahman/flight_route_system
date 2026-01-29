from django import forms
from .models import AirportNode

class AirportForm(forms.ModelForm):
    class Meta:
        model = AirportNode
        fields = ['code', 'name', 'duration', 'left', 'right']

class SearchLastNodeForm(forms.Form):
    start_node = forms.ModelChoiceField(queryset=AirportNode.objects.all())
    DIRECTION_CHOICES = [('left', 'Left'), ('right', 'Right')]
    direction = forms.ChoiceField(choices=DIRECTION_CHOICES)
from django import forms

class NodeSearchForm(forms.Form):
    airport_code = forms.CharField(label="Airport Code")
    current_position = forms.IntegerField(label="Current Position")
    direction = forms.ChoiceField(choices=[('L', 'Left'), ('R', 'Right')])
    n = forms.IntegerField(label="Nth Node")

class AirportForm(forms.Form):
    airport_code = forms.CharField(label="Airport Code")

class BetweenAirportsForm(forms.Form):
    from_airport = forms.CharField(label="From Airport")
    to_airport = forms.CharField(label="To Airport")

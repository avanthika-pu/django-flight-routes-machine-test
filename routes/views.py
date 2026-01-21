from django.shortcuts import render
from .forms import NodeSearchForm, AirportForm, BetweenAirportsForm
from .services import find_nth_node, longest_node, shortest_between

def nth_node_view(request):
    result = None
    form = NodeSearchForm(request.POST or None)

    if form.is_valid():
        result = find_nth_node(
            form.cleaned_data['airport_code'],
            form.cleaned_data['current_position'],
            form.cleaned_data['direction'],
            form.cleaned_data['n']
        )

    return render(request, 'nth_node.html', {'form': form, 'result': result})


def longest_node_view(request):
    result = None
    form = AirportForm(request.POST or None)

    if form.is_valid():
        result = longest_node(form.cleaned_data['airport_code'])

    return render(request, 'longest.html', {'form': form, 'result': result})


def shortest_between_view(request):
    result = None
    form = BetweenAirportsForm(request.POST or None)

    if form.is_valid():
        result = shortest_between(
            form.cleaned_data['from_airport'],
            form.cleaned_data['to_airport']
        )

    return render(request, 'shortest.html', {'form': form, 'result': result})

from .models import AirportRoute

def find_nth_node(airport, position, direction, n):
    if direction == 'L':
        target_pos = position - n
    else:
        target_pos = position + n

    return AirportRoute.objects.filter(
        airport_code=airport,
        position=target_pos
    ).first()


def longest_node(airport):
    return AirportRoute.objects.filter(
        airport_code=airport
    ).order_by('-duration').first()


def shortest_between(airport1, airport2):
    return AirportRoute.objects.filter(
        airport_code__in=[airport1, airport2]
    ).order_by('duration').first()

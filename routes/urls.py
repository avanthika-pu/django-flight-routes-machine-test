from django.urls import path
from .views import *

urlpatterns = [
    path('nth-node/', nth_node_view),
    path('longest/', longest_node_view),
    path('shortest/', shortest_between_view),
]

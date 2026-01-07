from django.urls import path
from vote.views import vote_view

urlpatterns = [
    path('', vote_view),
]

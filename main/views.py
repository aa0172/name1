from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import GymSession, Message
from accounts.models import UserProfile


def index(request):
    return render(request, 'main/index.html')


@login_required
def search(request):
    profiles = UserProfile.objects.exclude(user=request.user)

    district = request.GET.get('district')
    interest = request.GET.get('interest')
    age_group = request.GET.get('age_group')

    if district:
        profiles = profiles.filter(district=district)
    if interest:
        profiles = profiles.filter(interests=interest)
    if age_group:
        profiles = profiles.filter(age_group=age_group)

    context = {
        'profiles': profiles,
        'districts': UserProfile.DISTRICT_CHOICES,
        'interests': UserProfile.INTEREST_CHOICES,
        'age_groups': UserProfile.AGE_GROUP_CHOICES,
    }
    return render(request, 'main/search.html', context)


@login_required
def chat(request):
    messages = Message.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user)
    )

    # Get unique conversation partners
    partners = User.objects.filter(
        Q(sent_messages__receiver=request.user) |
        Q(received_messages__sender=request.user)
    ).distinct()

    context = {
        'messages': messages,
        'partners': partners,
    }
    return render(request, 'main/chat.html', context)
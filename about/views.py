from django.shortcuts import render, redirect
from .models import About, Admin
from contact.forms import SubscriptionForm


def about(request):
    about = About.objects.all()
    admin = Admin.objects.all()
    sub = SubscriptionForm(request.POST or None)
    if sub.is_valid():
        sub.save()
        return redirect('.')
    ctx = {
        'about': about,
        'admin': admin,
        'sub': sub,
    }
    return render(request, 'about.html', ctx)

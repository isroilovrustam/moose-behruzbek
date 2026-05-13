from django.shortcuts import render, redirect
from .forms import ContactForm, SubscriptionForm
from .models import ContactMe


def contact(request):
    contactme = ContactMe.objects.all()
    form = ContactForm(request.POST or None)
    sub = SubscriptionForm(request.POST or None)
    if sub.is_valid():
        sub.save()
        return redirect('.')
    if form.is_valid():
        form.save()
        return redirect('.')
    ctx = {
        'form': form,
        'contactme': contactme,
        'sub': sub,
    }
    return render(request, 'contact.html', ctx)

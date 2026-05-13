from django.forms import ModelForm
from .models import Contact, Subscription


class ContactForm(ModelForm):
    class Meta:
        model = Contact
        fields = "__all__"


class SubscriptionForm(ModelForm):
    class Meta:
        model = Subscription
        fields = "__all__"

from django.shortcuts import render, redirect
from about.models import Admin
from contact.forms import SubscriptionForm
from article.models import Article


def index(request):
    admin = Admin.objects.all()
    articles = Article.objects.all().order_by('-id')[:2]
    sub = SubscriptionForm(request.POST or None)
    if sub.is_valid():
        sub.save()
        return redirect('.')

    ctx = {
        'sub': sub,
        'admin': admin,
        'articles': articles,
    }
    return render(request, 'index.html', ctx)

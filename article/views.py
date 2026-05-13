from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from contact.forms import SubscriptionForm
from .models import Article
from about.models import Admin
from .forms import CommentForm


def article(request):
    articles = Article.objects.all().order_by('-id')
    p = Paginator(articles, 1)
    page = request.GET.get('page')
    articles = p.get_page(page)
    admin = Admin.objects.all()
    sub = SubscriptionForm(request.POST or None)
    if sub.is_valid():
        sub.save()
        return redirect('.')
    ctx = {'articles': articles, 'admin': admin, 'sub': sub}

    return render(request, 'blog.html', ctx)


def detail(request, pk):
    blog = Article.objects.get(id=pk)
    admin = Admin.objects.all()
    form = CommentForm(request.POST or None)
    if form.is_valid():
        com = form.save(commit=False)
        com.article = blog
        com.save()
        return redirect('.')

    ctx = {
        'blog': blog,
        'admin': admin,
        'form': form,
    }
    return render(request, 'blog-single.html', ctx)

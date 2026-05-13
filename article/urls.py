from django.urls import path
from .views import article, detail
urlpatterns = [
    path('', article, name='article'),
    path('detail/<int:pk>/', detail, name='detail'),
]
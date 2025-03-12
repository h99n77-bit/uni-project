from django.urls import path, include

from .views import HomeView, ListQuizView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('quiz/', ListQuizView.as_view(), name='quiz')
]

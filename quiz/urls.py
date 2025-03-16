from django.urls import path

from .views import HomeView, ListQuizView, DetailQuizView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('quiz/', ListQuizView.as_view(), name='quiz'),
    path('quiz/<int:pk>/', DetailQuizView.as_view(), name='detail-quiz')
]

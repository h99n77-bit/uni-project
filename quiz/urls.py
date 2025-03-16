from django.urls import path

from .views import HomeView, ListQuizView, DetailQuizView, submit_answer

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('quiz/', ListQuizView.as_view(), name='quiz'),
    path('quiz/<int:pk>/', DetailQuizView.as_view(), name='detail-quiz'),
    path('submit-answer/', submit_answer, name='submit_answer'),
]

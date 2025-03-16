from django.views.generic import TemplateView, DetailView

from .models import Quiz, Question


class HomeView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['latest_quizzes'] = Quiz.objects.all()[:3]
        except Exception as e:
            print(e)
        return context


class ListQuizView(TemplateView):
    template_name = 'quiz/quiz.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['latest_quizzes'] = Quiz.objects.all()[:3]
        except Exception as e:
            print(e)
        return context


class DetailQuizView(DetailView):
    template_name = 'quiz/detail_quiz.html'
    model = Quiz

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            questions = Question.objects.filter(quiz=kwargs.get('object'))
            context['questions'] = questions
            context['questions_count'] = len(questions)
        except Exception as e:
            print(e)
        return context

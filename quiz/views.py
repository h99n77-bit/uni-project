from django.views.generic import TemplateView, DetailView
from django.http import JsonResponse

from .models import Quiz, Question, Answer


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


def submit_answer(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        print(request.POST)
        answers = request.POST.get('answers')

        try:
            for answer in answers:
                question = Question.objects.get(pk=answer[0])
                if answer[1] == 1:
                    selected_option = 'o1'
                elif answer[1] == 2:
                    selected_option = 'o2'
                elif answer[1] == 3:
                    selected_option = 'o3'
                else:
                    selected_option = 'o4'

                Answer.objects.create(question=question, user=request.user,
                                      selected_option=selected_option)
            return JsonResponse({'status': 'success', 'message': 'جواب‌ها ثبت شدند!'})
        except Exception as e:
            print(e)
            return JsonResponse({'status': 'error', 'message': 'خطایی رخ داده است!'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'درخواست نامعتبر است!'}, status=400)

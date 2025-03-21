from django.db.models import F
from django.views.generic import TemplateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
import json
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


class DetailQuizView(LoginRequiredMixin, DetailView):
    template_name = 'quiz/detail_quiz.html'
    model = Quiz
    login_url = '/core/login/'
    redirect_field_name = 'next'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        quiz = self.object
        user = self.request.user

        questions = Question.objects.filter(quiz=quiz)
        context['questions'] = questions
        context['questions_count'] = questions.count()

        user_answers = Answer.objects.filter(user=user, question__quiz=quiz)

        if user_answers.count() == questions.count():
            correct_answers = user_answers.filter(selected_option=F('question__correct_option')).count()
            score = (correct_answers / questions.count()) * 100
            context['score'] = round(score, 2)
            context['has_finished'] = True
        else:
            context['has_finished'] = False

        return context


def submit_answer(request):
    if request.method == 'POST':
        try:
            # دیتا رو از request.body بخون و پارس کن
            print("Raw body:", request.body)  # برای دیباگ
            data = json.loads(request.body)
            print("Parsed data:", data)
            answers = data.get('answers')  # گرفتن لیست answers از JSON

            if not answers:
                return JsonResponse({'status': 'error', 'message': 'هیچ پاسخی ارسال نشده!'}, status=400)

            for answer in answers:
                question_id = answer[0]  # آیدی سوال
                option_number = answer[1]  # شماره گزینه

                # گرفتن سوال از دیتابیس
                question = Question.objects.get(pk=question_id)

                # مپ کردن شماره گزینه به فیلد مدل
                option_map = {
                    '1': 'o1',
                    '2': 'o2',
                    '3': 'o3',
                    '4': 'o4'
                }
                selected_option = option_map.get(str(option_number), 'o4')  # پیش‌فرض o4 اگه نامعتبر بود

                # ثبت جواب
                Answer.objects.create(
                    question=question,
                    user=request.user,
                    selected_option=selected_option
                )

            return JsonResponse({'status': 'success', 'message': 'جواب‌ها ثبت شدند!'})
        except json.JSONDecodeError as e:
            print("JSON Error:", str(e))
            return JsonResponse({'status': 'error', 'message': 'فرمت JSON نامعتبر است!'}, status=400)
        except Question.DoesNotExist:
            print("Question not found")
            return JsonResponse({'status': 'error', 'message': 'سوال پیدا نشد!'}, status=400)
        except Exception as e:
            print("Exception:", str(e))
            return JsonResponse({'status': 'error', 'message': 'خطایی رخ داده است!'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'درخواست نامعتبر است!'}, status=400)

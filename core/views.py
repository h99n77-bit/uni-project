from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.db.models import F
from django.urls import reverse_lazy
from django.views.generic import FormView, UpdateView

from quiz.models import Quiz, Answer
from .forms import SignUpForm, CustomLoginForm, EditProfileForm
from .models import CustomUser


class CustomLoginView(LoginView):
    form_class = CustomLoginForm
    template_name = 'core/login.html'
    success_url = reverse_lazy('home')


class SignUpUserView(FormView):
    template_name = 'core/signup.html'
    form_class = SignUpForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)


class ProfileView(LoginRequiredMixin, UpdateView):
    model = CustomUser
    form_class = EditProfileForm
    template_name = "core/profile.html"
    success_url = reverse_lazy("profile")

    def get_object(self, queryset=None):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        user_quizzes = Quiz.objects.filter(question__answer__user=user).distinct()

        quiz_results = []
        for quiz in user_quizzes:
            questions_count = quiz.question_set.count()
            correct_answers = Answer.objects.filter(
                user=user,
                question__quiz=quiz,
                selected_option=F('question__correct_option')
            ).count()

            if questions_count > 0:
                score = (correct_answers / questions_count) * 100
                quiz_results.append({
                    "quiz": quiz,
                    "score": round(score, 2),
                    "questions_count": questions_count,
                    "correct_answers": correct_answers,
                })

        context["quiz_results"] = quiz_results
        return context

from django.contrib.auth import login
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView
from django.shortcuts import render

from .models import CustomUser
from .forms import SignUpForm


class SignUpUserView(FormView):
    template_name = 'core/signup.html'
    form_class = SignUpForm
    success_url = reverse_lazy('login')  # بعد از ثبت‌نام کاربر رو به صفحه اصلی می‌فرسته

    def form_valid(self, form):
        user = form.save()  # کاربر جدید رو ذخیره می‌کنه
        login(self.request, user)  # بعد از ثبت‌نام کاربر رو لاگین می‌کنه
        return super().form_valid(form)

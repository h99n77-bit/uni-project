from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, include

from .views import SignUpUserView

urlpatterns = [
    path('signup/', SignUpUserView.as_view(), name='signup'),
    path('login/', LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]

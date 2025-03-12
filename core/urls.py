from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, include

from .views import SignUpUserView, CustomLoginView

urlpatterns = [
    path('signup/', SignUpUserView.as_view(), name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]

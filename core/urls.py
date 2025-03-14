from django.contrib.auth.views import LogoutView
from django.urls import path

from .views import SignUpUserView, CustomLoginView, ProfileView

urlpatterns = [
    path('signup/', SignUpUserView.as_view(), name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
]

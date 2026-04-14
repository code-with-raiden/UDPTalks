from django.urls import path
from .views import *

urlpatterns = [
    path('', signup,name="signup"),
    path('login/', log_in,name="login"),
]
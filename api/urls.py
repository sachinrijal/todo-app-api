
from django.urls import path
from . import views

urlpatterns = [
    path('todo/',views.TodoView.as_view()),
    path('todo/<int:pk>',views.TodooperationView.as_view()),

    # user register and login
    path('user/register/',views.UserregisterView.as_view()),
    path('user/login/',views.UserloginView.as_view())
]
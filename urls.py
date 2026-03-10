from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home_view, name='home'),
    path('category/<int:category_id>/', views.category_view, name='category'),
    path('start_quiz/<int:category_id>/', views.start_quiz, name='start_quiz'),
    path('quiz/question/', views.quiz_question, name='quiz_question'),
    path('quiz/check_answer/', views.check_answer, name='check_answer'),
    path('quiz/result/', views.quiz_result, name='quiz_result'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('lessons/', views.lessons, name='lessons'),
    path('lessons/general-knowledge/', views.general_knowledge, name='general_knowledge'),
    path('lessons/sports/', views.sports, name='sports'),
    path('lessons/art-culture/', views.art_culture, name='art_culture'),
    
]


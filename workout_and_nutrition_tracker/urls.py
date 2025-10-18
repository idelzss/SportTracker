from modulefinder import packagePathMap

from django.urls import path
from . import views

urlpatterns = [
    path('main/', views.main, name='main'),
    path('register/', views.register, name='register'),
    path('login/', views.Login, name='login'),
    path('creating_training_plan/', views.set_training_schedule, name='setting_training_plan'),
    path('add_food/', views.add_food, name='add_food'),
    path('logout/', views.logout_func, name='logout'),
    path('my_schedule/', views.my_schedule, name='my_schedule'),
    path('nutrition_summary/', views.get_nutrition_sum_today, name='get_nutrition_sum_today'),

]
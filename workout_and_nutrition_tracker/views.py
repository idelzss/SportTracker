
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.http import HttpResponseRedirect, HttpResponse
from django.shortcuts import render, redirect
import requests
from decouple import config
from django.utils import timezone
from api.views import *

from workout_and_nutrition_tracker.forms import AuthenticationForm, NewUserForm, FoodForm, ScheduleForm
from workout_and_nutrition_tracker.models import Food, Food_user, Training, TrainingUserSchedule

API_KEY = config('API_KEY')

def get_nutrition_for_food(query: str):
    headers = {"X-Api-Key": API_KEY}
    url = f"https://api.calorieninjas.com/v1/nutrition?query={query}"
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise Exception(f"CalorieNinjas API error: {response.text}")
    data = response.json()
    if data.get('items'):
        item = data['items'][0]
        return {
            "calories": item.get('calories', 0),
            "protein": item.get('protein_g', 0),
            "fat": item.get('fat_total_g', 0),
            "carbs": item.get('carbohydrates_total_g', 0)
        }

    return {"calories": 0, "protein": 0, "fat": 0, "carbs": 0}



def main(request):
    return render(request, template_name="main.html")


def register(request):
    if request.method == "POST":
        form = NewUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "You have successfully registered.")
            return redirect("main")
        messages.error(request, "Invalid username or password.")
    form = NewUserForm()
    return render(request=request, template_name="register.html", context={"register_form": form})

def Login(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, "You have successfully logged in.")
                return redirect("main")
            else:
                messages.error(request, "Invalid username or password.")

    form = AuthenticationForm()
    return render(request=request, template_name="login.html", context={"login_form": form})

def logout_func(request):
    logout(request)
    messages.success(request, "You have successfully logged out.")
    return redirect("main")


def add_food(request):

    user = request.user

    if request.method == "POST":
        form = FoodForm(data=request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            grams = form.cleaned_data['grams']

            nutrition = get_nutrition_for_food(name)

            food = Food.objects.create(
                user=user,
                name=name,
                grams=grams,
                calories=int(nutrition['calories'] * grams / 100),
                protein_g=int(nutrition['protein'] * grams / 100),
                fat_g=int(nutrition['fat'] * grams / 100),
                carbohydrates_g=int(nutrition['carbs'] * grams / 100)
            )
            food.save()
            return redirect('get_nutrition_sum_today')
    form = FoodForm()
    return render(request=request, template_name="add_food_form.html", context={"nutrition_form": form})



def get_nutrition_sum_today(request):

    user = request.user

    today = timezone.now().date()
    foods_today = Food.objects.filter(user=user, created_at__date=today)

    eaten_calories = sum(f.calories for f in foods_today)
    eaten_protein = sum(f.protein_g for f in foods_today)
    eaten_fat = sum(f.fat_g for f in foods_today)
    eaten_carbs = sum(f.carbohydrates_g for f in foods_today)

    daily = Food_user.objects.filter(user=user).last()
    if not daily:
        return HttpResponse("Щоденний план не знайдено.", status=404)

    remaining = {
        "calories_left": daily.calories - eaten_calories,
        "protein_left": daily.protein_g - eaten_protein,
        "fat_left": daily.fat_g - eaten_fat,
        "carbs_left": daily.carbohydrates_g - eaten_carbs
    }
    return render(request=request, template_name="nutrition_summary.html", context={"remaining": remaining})




def my_schedule(request):
    schedule = TrainingUserSchedule.objects.filter(user=request.user)
    return render(request, 'my_schedule.html', {'schedule': schedule})



def set_training_schedule(request):
    if request.method == 'POST':
        form = ScheduleForm(request.POST)
        if form.is_valid():
            days = form.cleaned_data['days']
            groups = form.cleaned_data['muscle_groups']
            if len(days) != len(groups):
                form.add_error(None, "Кількість днів і груп м’язів має збігатися.")
            else:
                for day, group in zip(days, groups):
                    training = Training.objects.filter(day_on_week=day, muscle_group=group).first()
                    TrainingUserSchedule.objects.update_or_create(
                        user=request.user,
                        day_on_week=day,
                        muscle_group=group,
                        defaults={'training': training}
                    )
            return redirect('my_schedule')
    else:
        form = ScheduleForm()
    return render(request, 'schedule_form.html', {'schedule_form': form})

    



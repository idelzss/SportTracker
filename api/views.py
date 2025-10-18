from pickle import FALSE

from django.template.context_processors import request
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .serializers import TrainingSerializer, FoodSerializer
from workout_and_nutrition_tracker.models import Training, Food_user



class TrainingViewSet(viewsets.ModelViewSet):
    serializer_class = TrainingSerializer
    queryset = Training.objects.all()
    http_method_names = ['get']

    @extend_schema(summary="Get summary a training",
                   description="Get summary a training",
                   responses={})
    @action(detail=True, methods=['get'])
    def summary(self, request):
        training = Training.objects.count()
        chest_and_back = Training.objects.filter(muscle_group='chest + back').count()
        triceps_and_biceps = Training.objects.filter(muscle_group='triceps + biceps').count()
        legs_and_shoulders = Training.objects.filter(muscle_group='legs + shoulders').count()
        completely_up = Training.objects.filter(muscle_group='completely up').count()
        completely_down = Training.objects.filter(muscle_group='completely down').count()
        return Response({
            'training': training,
            'chest_and_back': chest_and_back,
            'triceps_and_biceps': triceps_and_biceps,
            'legs_and_shoulders': legs_and_shoulders,
            'completely_up': completely_up,
            'completely_down': completely_down,
        })

class FoodViewSet(viewsets.ModelViewSet):
    serializer_class = FoodSerializer
    queryset = Food_user.objects.all()
    http_method_names = ['post','delete', 'get']

    @extend_schema(summary="Get summary cpcf",
                   description="Обчислює базові калорії, білки, жири та вуглеводи для я"
        "користувача на основі його параметрів "
        "(стать, вага, зріст, вік, активність, бажана вага).",
                   responses=FoodSerializer)

    @action(detail=False, methods=['get'])
    def cpcf(self, request):
        user = request.user
        gender = user.gender
        weight = user.current_weight
        desired_weight = user.desired_weight
        height = user.height
        age = user.how_old
        activity = user.activity



        if gender == 'male':
            default_calories = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            default_calories = 10 * weight + 6.25 * height - 5 * age - 161

        TDEE_to_maintain = default_calories*activity

        if gender == 'male':
            maintain = {
                "calories": TDEE_to_maintain,
                "protein_g": weight * 1.8,
                "fat_g": TDEE_to_maintain * 0.25 / 9,
                "carbs_g": (TDEE_to_maintain - ((weight * 1.8) * 4 + (TDEE_to_maintain * 0.25))) / 4,
            }

            cut = {
                "calories": TDEE_to_maintain * 0.85,
                "protein_g": weight * 2,
                "fat_g": (TDEE_to_maintain * 0.85) * 0.25 / 9,
                "carbs_g": ((TDEE_to_maintain * 0.85) - ((weight * 2) * 4 + (TDEE_to_maintain * 0.85) * 0.25)) / 4,
            }

            bulk = {
                "calories": TDEE_to_maintain * 1.15,
                "protein_g": weight * 2,
                "fat_g": (TDEE_to_maintain * 1.15) * 0.25 / 9,
                "carbs_g": ((TDEE_to_maintain * 1.15) - ((weight * 2) * 4 + (TDEE_to_maintain * 1.15) * 0.25)) / 4,
            }


        else:
            maintain = {
                "calories": TDEE_to_maintain,
                "protein_g": weight * 1.6,
                "fat_g": TDEE_to_maintain * 0.25 / 9,
                "carbs_g": (TDEE_to_maintain - ((weight * 1.6) * 4 + TDEE_to_maintain * 0.25)) / 4,
            }

            cut = {
                "calories": TDEE_to_maintain * 0.85,
                "protein_g": weight * 1.8,
                "fat_g": (TDEE_to_maintain * 0.85) * 0.25 / 9,
                "carbs_g": ((TDEE_to_maintain * 0.85) - ((weight * 1.8) * 4 + (TDEE_to_maintain * 0.85) * 0.25)) / 4,
            }

            bulk = {
                "calories": TDEE_to_maintain * 1.15,
                "protein_g": weight * 1.8,
                "fat_g": (TDEE_to_maintain * 1.15) * 0.25 / 9,
                "carbs_g": ((TDEE_to_maintain * 1.15) - ((weight * 1.8) * 4 + (TDEE_to_maintain * 1.15) * 0.25)) / 4,
            }


        if desired_weight < weight:
                mode = "cut"
                data = cut
        elif desired_weight > weight:
                mode = "bulk"
                data = bulk
        else:
                mode = "maintain"
                data = maintain

        Food_user.objects.get_or_create(
                user=user,
                mode=mode,
                calories=data["calories"],
                protein_g=data["protein_g"],
                fat_g=data['fat_g'],
                carbohydrates_g=data['carbs_g'],

            )

        return  Response({
                "mode": mode,
                "calories": data["calories"],
                "protein gram": data["protein_g"],
                "fat gram": data["fat_g"],
                "carbohydrates gram": data["carbs_g"],

            })






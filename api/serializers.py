from rest_framework import serializers

from workout_and_nutrition_tracker.models import *

class TrainingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Training
        fields = '__all__'

class FoodSerializer(serializers.ModelSerializer):
    class Meta:
        model = Food_user
        fields = '__all__'

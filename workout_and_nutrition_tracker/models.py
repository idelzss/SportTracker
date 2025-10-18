from django.contrib.auth.models import AbstractUser
from django.db import models

class Training(models.Model):

    MUSCLE_GROUP_CHOICES = (
        ('chest + back', 'Chest + back'),
        ('triceps + biceps', 'Triceps + biceps'),
        ('legs + shoulders', 'Legs + shoulders'),
        ('completely up', 'Completely up'),
        ('completely down', 'Completely down'),

    )
    DAY_CHOICES = (
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
        ('saturday', 'Saturday'),
        ('sunday', 'Sunday'),
    )



    train_name = models.CharField(max_length=100, blank=True, null=True)
    muscle_group = models.CharField(max_length=150, choices=MUSCLE_GROUP_CHOICES, default='chest + back', blank=True, null=True)
    day_on_week = models.CharField(max_length=10, choices=DAY_CHOICES, default='monday')
    video_URL = models.URLField(blank=True, null=True)
    exercise = models.TextField(blank=True)

    def __str__(self):
        return (f"Назва: {self.train_name}\n"
                f"Вправи {self.exercise}\n"
                f"Відео: {self.video_URL}\n")


class User(AbstractUser):
    SEDENTARY = 1.2
    LIGHT = 1.375
    MODERATE = 1.55
    ACTIVE = 1.725
    VERY_ACTIVE = 1.9

    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )

    ACTIVITY_CHOICES = [
        (SEDENTARY, "Малорухливий"),
        (LIGHT, "Легка активність"),
        (MODERATE, "Середня активність"),
        (ACTIVE, "Висока активність"),
        (VERY_ACTIVE, "Дуже висока активність")
    ]
    trainings = models.ManyToManyField('Training', related_name='users', blank=True)
    how_old = models.IntegerField(blank=True, null=True)
    height = models.IntegerField(blank=True, null=True)
    current_weight = models.FloatField(blank=True, null=True)
    desired_weight = models.FloatField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True, choices=GENDER_CHOICES)
    activity = models.FloatField(blank=True, null=True, choices=ACTIVITY_CHOICES, default=MODERATE)


class Food_user(models.Model):
    MODE_CHOICES = [
        ('cut', 'Схуднення'),
        ('maintain', 'Підтримка'),
        ('bulk', 'Набір маси'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mode = models.CharField(max_length=20, choices=MODE_CHOICES)
    calories = models.IntegerField()
    protein_g = models.IntegerField()
    carbohydrates_g = models.IntegerField()
    fat_g = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"In day you need: {self.calories} - {self.protein_g} - {self.carbohydrates_g}"

class Food(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    grams = models.FloatField()
    calories = models.IntegerField()
    protein_g = models.IntegerField()
    carbohydrates_g = models.IntegerField()
    fat_g = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

class TrainingUserSchedule(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    day_on_week = models.CharField(max_length=10, choices=Training.DAY_CHOICES)
    muscle_group = models.CharField(max_length=150, choices=Training.MUSCLE_GROUP_CHOICES)
    training = models.ForeignKey(Training, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.day_on_week} - {self.muscle_group}"


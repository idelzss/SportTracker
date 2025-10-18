from django import forms
from .models import User, Training
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class NewUserForm(UserCreationForm):

    class Meta:
        model = User
        fields = ['username', 'gender', 'current_weight',  'desired_weight', 'activity', 'height', 'how_old', 'password1', 'password2']


    def save(self, commit=True):
        user = super(NewUserForm, self).save(commit=False)
        user.username = self.cleaned_data['username']
        user.gender = self.cleaned_data['gender']
        user.current_weight = self.cleaned_data['current_weight']
        user.desired_weight = self.cleaned_data['desired_weight']
        user.activity = self.cleaned_data['activity']
        user.height = self.cleaned_data['height']
        user.how_old = self.cleaned_data['how_old']
        if commit:
            user.save()
        return user

class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Username', max_length=100)
    password = forms.CharField(label='Password', widget=forms.PasswordInput)


class FoodForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100)
    grams = forms.IntegerField(label='Grams')


class ScheduleForm(forms.Form):
    days = forms.MultipleChoiceField(
        choices=Training.DAY_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        label="Оберіть дні тренувань"
    )

    muscle_groups = forms.MultipleChoiceField(
        choices=Training.MUSCLE_GROUP_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        label="Оберіть групи м’язів"
    )

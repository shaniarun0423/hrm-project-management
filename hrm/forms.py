from django import forms
from django.contrib.auth.models import User
from .models import Task
from .models import Project
from .models import User
from .models import TaskComment


class UserCreateForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput,
        min_length=8
    )

    role = forms.ChoiceField(
        choices=[
            ('PROJECT_MANAGER', 'Project Manager'),
            ('EMPLOYEE', 'Employee'),
        ]
    )

    phone = forms.CharField(
        max_length=15,
        required=False
    )

    class Meta:
        model = User

        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
        ]



class EmployeeCreateForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)

        user.set_password(
            self.cleaned_data['password']
        )

        if commit:
            user.save()

        return user




class TaskCommentForm(forms.ModelForm):

    class Meta:
        model = TaskComment

        fields = ['comment']

        widgets = {
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your comment...',
                'rows': 3
            })
        }
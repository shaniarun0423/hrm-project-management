
from django import forms
from .models import Task
from .models import Project

# Change this import to your actual custom User model
from django.contrib.auth import get_user_model

User = get_user_model()


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task

        fields = [
            'project',
            'title',
            'description',
            'assigned_to',
            'priority',
            'status',
            'start_date',
            'deadline',
        ]

        widgets = {
            'start_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'deadline': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def __init__(self, *args, user=None, **kwargs):

        super().__init__(*args, **kwargs)

        if user:

            role = getattr(
                getattr(user, 'userprofile', None),
                'role',
                None
            )

            if role == 'PROJECT_MANAGER':
                self.fields['project'].queryset = (
                    Project.objects.filter(created_by=user)
                )

            elif user.is_superuser or role == 'SUPER_ADMIN':
                self.fields['project'].queryset = Project.objects.all()

            self.fields['assigned_to'].queryset = User.objects.filter(
                userprofile__role='EMPLOYEE',
                is_active=True
            )


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction

from ..models import UserProfile
from ..forms import UserCreateForm
from ..permissions import role_required 
from django.contrib.auth.decorators import login_required

from ..models import Project
from ..models import Task


# def project_manager_dashboard(request):
#     return render(
#         request,
#         'project_manager/dashboard.html'
#     )
@login_required
def project_manager_dashboard(request):

    user = request.user

    my_projects = Project.objects.filter(
    manager=user
    )   

    my_tasks = Task.objects.filter(
        project__in=my_projects
    )

    context = {
        'total_projects': my_projects.count(),
        'total_tasks': my_tasks.count(),
        'pending_tasks': my_tasks.filter(
            status='PENDING'
        ).count(),
        'completed_tasks': my_tasks.filter(
            status='COMPLETED'
        ).count(),
    }

    return render(
        request,
        'project_manager/dashboard.html',
        context
    )
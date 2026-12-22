
from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction

from ..models import UserProfile
from ..models import Project
from ..forms import UserCreateForm
from ..permissions import role_required 
from django.contrib.auth.decorators import login_required


def employee_dashboard(request):
    return render(
        request,
        'employee/dashboard.html'
    )


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User

from hrm.models import UserProfile
from ..forms import EmployeeCreateForm


@login_required
def employee_create(request):

    # Only Project Managers can create employees
    if not hasattr(request.user, 'userprofile'):
        return redirect('login')

    if request.user.userprofile.role != 'PROJECT_MANAGER':
        return redirect('login')

    if request.method == 'POST':

        form = EmployeeCreateForm(request.POST)

        if form.is_valid():

            # Create Django User
            employee = form.save()

            # Create Employee Profile
            UserProfile.objects.create(
                user=employee,
                role='EMPLOYEE',
                reporting_manager=request.user
            )

            messages.success(
                request,
                'Employee created successfully!'
            )

            return redirect('employee_list')

    else:
        form = EmployeeCreateForm()

    return render(
        request,
        'employee/employee_create.html',
        {'form': form}
    )

@login_required
def employee_list(request):

    profile = request.user.userprofile

    if profile.role == 'PROJECT_MANAGER':

        employees = User.objects.filter(
            userprofile__role='EMPLOYEE',
            userprofile__reporting_manager=request.user
        ).select_related('userprofile')

    elif profile.role == 'SUPERADMIN':

        employees = User.objects.filter(
            userprofile__role='EMPLOYEE'
        ).select_related('userprofile')

    else:
        employees = User.objects.none()

    return render(
        request,
        'employee/employee_list.html',
        {
            'employees': employees
        }
    )

@login_required
def employee_projects(request, employee_id):

    employee = get_object_or_404(
        User,
        id=employee_id
    )

    projects = Project.objects.filter(
        tasks__assigned_to=employee
    ).distinct()

    return render(
        request,
        'employee/employee_projects.html',
        {
            'employee': employee,
            'projects': projects,
        }
    )


@login_required
def employee_profile(request):

    user = request.user

    profile = getattr(user, 'userprofile', None)

    context = {
        'user': user,
        'profile': profile,
    }

    return render(
        request,
        'employee/profile.html',
        context
    )
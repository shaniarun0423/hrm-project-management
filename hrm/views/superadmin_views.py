
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction

from ..models import UserProfile
from ..forms import UserCreateForm
from ..permissions import role_required


@role_required('SUPERADMIN')
def superadmin_dashboard(request):

    context = {
        'total_users': User.objects.filter(
            is_active=True
        ).count(),

        'total_managers': UserProfile.objects.filter(
            role='PROJECT_MANAGER',
            user__is_active=True
        ).count(),

        'total_employees': UserProfile.objects.filter(
            role='EMPLOYEE',
            user__is_active=True
        ).count(),
    }

    return render(
        request,
        'superadmin/dashboard.html',
        context
    )


@role_required('SUPERADMIN')
def create_user(request):

    if request.method == 'POST':

        form = UserCreateForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                user = form.save(commit=False)

                password = form.cleaned_data['password']
                role = form.cleaned_data['role']
                phone = form.cleaned_data['phone']

                user.set_password(password)
                user.save()

                UserProfile.objects.create(
                    user=user,
                    role=role,
                    phone=phone
                )

            messages.success(
                request,
                'User account created successfully!'
            )

            return redirect('user_list')

    else:
        form = UserCreateForm()

    return render(
        request,
        'superadmin/create_user.html',
        {'form': form}
    )


@role_required('SUPERADMIN')
def user_list(request):

    users = UserProfile.objects.select_related(
        'user'
    ).exclude(
        role='SUPERADMIN'
    ).order_by('-id')

    return render(
        request,
        'superadmin/users.html',
        {'users': users}
    )

@role_required('SUPERADMIN')

def remove_user(request, user_id):

    user = get_object_or_404(User, id=user_id)

    # Prevent deleting superadmin
    if user.is_superuser:
        messages.error(request, "Super Admin cannot be removed.")
        return redirect('manage_users')

    username = user.username

    user.delete()

    messages.success(
        request,
        f"User {username} removed successfully."
    )

    return redirect('user_list')

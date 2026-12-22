from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from ..models import UserProfile

def get_role_redirect(user):

    # Super Admin
    if user.is_superuser:
        return 'superadmin_dashboard'

    # Get user role safely
    try:
        role = user.userprofile.role

    except UserProfile.DoesNotExist:
        return None

    # Redirect based on role
    if role == 'SUPERADMIN':
        return 'superadmin_dashboard'

    elif role == 'PROJECT_MANAGER':
        return 'project_manager_dashboard'

    elif role == 'EMPLOYEE':
        return 'employee_dashboard'

    return None


def custom_login(request):

    # If already logged in, redirect to the correct dashboard
    if request.user.is_authenticated:

        role_url = get_role_redirect(request.user)

        if role_url:
            return redirect(role_url)

        # User has no valid role/profile
        logout(request)

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Check role before login
            role_url = get_role_redirect(user)

            if role_url:

                login(request, user)

                return redirect(role_url)

            else:

                messages.error(
                    request,
                    'Your account has no valid role. Please contact Super Admin.'
                )

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'accounts/login.html')


@login_required
def custom_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('custom_login')
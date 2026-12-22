from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


def role_required(*allowed_roles):

    def decorator(view_func):

        @login_required
        def wrapper(request, *args, **kwargs):

            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            try:
                role = request.user.userprofile.role
            except Exception:
                return HttpResponseForbidden(
                    'Access Denied'
                )

            if role not in allowed_roles:
                return HttpResponseForbidden(
                    'You do not have permission.'
                )

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from ..models import TaskActivity


@login_required
def activity_list(request):

    # Get all employee activities
    activities = TaskActivity.objects.all().order_by('-created_at')

    context = {
        'activities': activities,
        'total_activities': activities.count(),
    }

    return render(
        request,
        'activities/activity_list.html',
        context
    )
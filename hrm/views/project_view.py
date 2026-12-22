
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST

from ..models import Project


# LIST PROJECTS
def project_list(request):

    projects = Project.objects.all().order_by('-created_at')

    return render(request, 'projects/project_list.html', {
        'projects': projects
    })


# CREATE PROJECT
def project_create(request):

    managers = User.objects.filter(
        userprofile__role='project_manager',
        is_active=True
    )

    if request.method == 'POST':

        name = request.POST.get('name')
        description = request.POST.get('description')
        manager_id = request.POST.get('manager')
        start_date = request.POST.get('start_date')
        deadline = request.POST.get('deadline')
        status = request.POST.get('status')

        if not name or not start_date or not deadline:
            messages.error(request, 'Please fill required fields.')
            return redirect('project_create')

        if deadline < start_date:
            messages.error(request, 'Deadline must be after start date.')
            return redirect('project_create')

        manager = None

        if manager_id:
            manager = get_object_or_404(User, id=manager_id)

        Project.objects.create(
            name=name,
            description=description,
            manager=manager,
            start_date=start_date,
            deadline=deadline,
            status=status
        )

        messages.success(request, 'Project created successfully!')

        return redirect('project_list')

    return render(request, 'projects/project_create.html', {
        'managers': managers
    })


# UPDATE PROJECT
def project_update(request, pk):

    project = get_object_or_404(Project, pk=pk)

    managers = User.objects.filter(
        userprofile__role='project_manager',
        is_active=True
    )

    if request.method == 'POST':

        project.name = request.POST.get('name')
        project.description = request.POST.get('description')
        project.start_date = request.POST.get('start_date')
        project.deadline = request.POST.get('deadline')
        project.status = request.POST.get('status')

        manager_id = request.POST.get('manager')

        if manager_id:
            project.manager = get_object_or_404(User, id=manager_id)
        else:
            project.manager = None

        project.save()

        messages.success(request, 'Project updated successfully!')

        return redirect('project_list')

    return render(request, 'projects/project_update.html', {
        'project': project,
        'managers': managers
    })


# DELETE PROJECT
@require_POST
def project_delete(request, pk):

    project = get_object_or_404(Project, pk=pk)

    project.delete()

    messages.success(request, 'Project deleted successfully!')

    return redirect('project_list')

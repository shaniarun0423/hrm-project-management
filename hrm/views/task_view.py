
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.contrib.auth.models import User

from ..models import Task, Project
from ..taskform import TaskForm

from ..models import TaskComment
from ..forms import TaskCommentForm

# CREATE TASK
@login_required
def task_create(request):

    role = getattr(
        getattr(request.user, 'userprofile', None),
        'role',
        None
    )

    if not (
        request.user.is_superuser or
        role in ['super_admin', 'SUPER_ADMIN', 'SUPERADMIN',
                 'project_manager', 'PROJECT_MANAGER']
    ):
        messages.error(request, 'Permission denied.')
        return redirect('task_list')

    # Project dropdown
    if request.user.is_superuser or role in [
        'super_admin', 'SUPER_ADMIN', 'SUPERADMIN'
    ]:
        projects = Project.objects.all()

    else:
        projects = Project.objects.filter(manager=request.user)

    # Employee dropdown
    employees = User.objects.filter(
        userprofile__role='employee',
        is_active=True
    )

    if request.method == 'POST':

        project_id = request.POST.get('project')
        title = request.POST.get('title')
        description = request.POST.get('description')
        employee_id = request.POST.get('assigned_to')
        deadline = request.POST.get('deadline')
        status = request.POST.get('status')

        if not project_id or not title or not employee_id or not deadline:
            messages.error(request, 'Please fill required fields.')
            return redirect('task_create')

        project = get_object_or_404(
            projects,
            id=project_id
        )

        employee = get_object_or_404(
            employees,
            id=employee_id
        )

        Task.objects.create(
            project=project,
            title=title,
            description=description,
            assigned_to=employee,
            deadline=deadline,
            status=status
        )

        messages.success(request, 'Task created successfully!')

        return redirect('task_list')

    return render(request, 'task/task_create.html', {
        'projects': projects,
        'employees': employees
    })



# TASK LIST
@login_required
def task_list(request):

    role = getattr(
        getattr(request.user, 'userprofile', None),
        'role',
        None
    )

    if request.user.is_superuser or role in [
        'super_admin', 'SUPER_ADMIN', 'SUPERADMIN'
    ]:
        tasks = Task.objects.all()

    elif role in ['project_manager', 'PROJECT_MANAGER']:
        tasks = Task.objects.filter(
            project__manager=request.user
        )

    else:
        tasks = Task.objects.filter(
            assigned_to=request.user
        )

    tasks = tasks.select_related(
        'project', 'assigned_to'
    ).order_by('-id')

    return render(request, 'task/task_list.html', {
        'tasks': tasks,
        'role': role
    })



# UPDATE TASK
@login_required
def task_update(request, pk):

    task = get_object_or_404(Task, id=pk)

    if request.method == 'POST':

        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.status = request.POST.get('status')

        project_id = request.POST.get('project')

        if project_id:
            task.project_id = project_id

        task.save()

        messages.success(request, 'Task updated successfully!')

        return redirect('task_list')

    projects = Project.objects.all()

    return render(request, 'task/task_update.html', {
        'task': task,
        'projects': projects
    })




# DELETE TASK
@login_required
def task_delete(request, pk):

    role = getattr(
        getattr(request.user, 'userprofile', None),
        'role',
        None
    )

    if not (
        request.user.is_superuser or
        role in ['super_admin', 'SUPER_ADMIN', 'SUPERADMIN',
                 'project_manager', 'PROJECT_MANAGER']
    ):
        messages.error(request, 'Permission denied.')
        return redirect('task_list')

    if request.user.is_superuser or role in [
        'super_admin', 'SUPER_ADMIN', 'SUPERADMIN'
    ]:
        tasks = Task.objects.all()

    else:
        tasks = Task.objects.filter(project__manager=request.user)

    task = get_object_or_404(tasks, pk=pk)

    if request.method == 'POST':

        task.delete()

        messages.success(request, 'Task deleted successfully!')

        return redirect('task_list')

    return render(request, 'task/task_delete.html', {
        'task': task
    })













@login_required
def task_comments(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    role = getattr(
        getattr(request.user, 'userprofile', None),
        'role',
        None
    )

    is_allowed = (
        request.user.is_superuser
        or role in ['SUPERADMIN', 'SUPER_ADMIN']
        or task.assigned_to == request.user
        or task.project.manager == request.user
        or task.project.created_by == request.user
    )

    if not is_allowed:
        messages.error(request, "Permission denied.")
        return redirect('task_list')

    if request.method == 'POST':

        form = TaskCommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)

            comment.task = task
            comment.user = request.user

            comment.save()

            messages.success(
                request,
                "Comment added successfully."
            )

            return redirect(
                'task_comments',
                task_id=task.id
            )

    else:
        form = TaskCommentForm()

    comments = task.comments.select_related(
        'user'
    ).order_by('-created_at')

    return render(request, 'task/task_comments.html', {
        'task': task,
        'form': form,
        'comments': comments
    })












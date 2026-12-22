from django.urls import path

from .views import (
    auth_views,
    superadmin_views,
    project_managers_view,
    employee,
    project_view,
    task_view,
    activity_view,
 
)

urlpatterns = [

     # Custom Login and Logout
     
    path(
        'login/',
        auth_views.custom_login,
        name='custom_login'
    ),

    path(
        'logout/',
        auth_views.custom_logout,
        name='custom_logout'
    ),

    # Super Admin
   
    path(
        'superadmin/dashboard/',
        superadmin_views.superadmin_dashboard,
        name='superadmin_dashboard'
    ),

    path(
        'superadmin/create-user/',
        superadmin_views.create_user,
        name='create_user'
    ),

    path(
        'superadmin/users/',
        superadmin_views.user_list,
        name='user_list'
    ),
    path(
         'superadmin/users/remove/<int:user_id>/',
          superadmin_views.remove_user,
          name='remove_user'
        ),
     path(
        'project_manager/dashboard/',
        project_managers_view.project_manager_dashboard,
        name='project_manager_dashboard'
    ),
    path(
        'employee/dashboard/',
        employee.employee_dashboard,
        name='employee_dashboard'
    ),
    
 path(
        'employee/employee_list/',
        employee.employee_list,
        name='employee_list'
    ),
      path(
        'employee_create/',
        employee.employee_create,
        name='employee_create'
    ),

    path(
        'employee_list/',
        employee.employee_list,
        name='employee_list'
    ),

    path(
    'employee/<int:employee_id>/projects/',employee.employee_projects,
    name='employee_projects'
    ),
    path('profile/', employee.employee_profile, name='employee_profile' ),
    path('projects/', project_view.project_list, name='project_list'),

    path('projects/create/', project_view.project_create, name='project_create'),

    path('projects/update/<int:pk>/', project_view.project_update, name='project_update'),

    path('projects/delete/<int:pk>/', project_view.project_delete, name='project_delete'),

    path('tasks/',task_view.task_list,name='task_list'),

    path('tasks/create/', task_view.task_create, name='task_create'),

    path('tasks/edit/<int:pk>/', task_view.task_update, name='task_update'),

    path('tasks/delete/<int:pk>/', task_view.task_delete, name='task_delete'),
      path(
        'activities/',
        activity_view.activity_list,
        name='activity_list'
    ),

    path('task/<int:task_id>/comments/',task_view.task_comments, name='task_comments'),
]


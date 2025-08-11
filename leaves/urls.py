# leaves/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Employee views
    path('', views.EmployeeLeaveListView.as_view(), name='employee_leave_list'),
    path('new/', views.EmployeeLeaveCreateView.as_view(), name='leave_create'),
    path('<int:pk>/update/', views.EmployeeLeaveUpdateView.as_view(), name='leave_update'),
    path('<int:pk>/delete/', views.EmployeeLeaveDeleteView.as_view(), name='leave_delete'),

    # Staff/HR views
    path('staff/', views.StaffLeaveListView.as_view(), name='staff_leave_list'),
    path('staff/<int:pk>/update/', views.StaffLeaveUpdateView.as_view(), name='staff_leave_update'),
    
    # Superuser override
    path('superuser/<int:pk>/delete/', views.SuperuserLeaveDeleteView.as_view(), name='superuser_leave_delete'),
    path('register/', views.register, name='register'),
]
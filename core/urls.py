from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_redirect, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_redirect, name='dashboard'),

    path('dashboard/users/', views.UserListView.as_view(), name='user_list'),
    path('dashboard/users/add/', views.UserCreateView.as_view(), name='user_add'),
    path('dashboard/users/edit/<int:pk>/', views.UserUpdateView.as_view(), name='user_edit'),
    path('dashboard/users/delete/<int:pk>/', views.UserDeleteView.as_view(), name='user_delete'),

    path('dashboard/departments/', views.DepartmentListView.as_view(), name='department_list'),
    path('dashboard/departments/add/', views.DepartmentCreateView.as_view(), name='department_add'),

    path('dashboard/classrooms/', views.ClassroomListView.as_view(), name='classroom_list'),
    path('dashboard/classrooms/add/', views.ClassroomCreateView.as_view(), name='classroom_add'),
    path('dashboard/classrooms/edit/<int:pk>/', views.ClassroomUpdateView.as_view(), name='classroom_edit'),
    path('dashboard/classrooms/delete/<int:pk>/', views.ClassroomDeleteView.as_view(), name='classroom_delete'),

    path('dashboard/circulars/', views.CircularListView.as_view(), name='circular_list'),
    path('dashboard/circulars/add/', views.CircularCreateView.as_view(), name='circular_add'),
    path('dashboard/circulars/edit/<int:pk>/', views.CircularUpdateView.as_view(), name='circular_edit'),
    path('dashboard/circulars/delete/<int:pk>/', views.CircularDeleteView.as_view(), name='circular_delete'),

    path('dashboard/exams/', views.ExamListView.as_view(), name='exam_list'),
    path('dashboard/exams/add/', views.ExamCreateView.as_view(), name='exam_add'),

    path(
    'dashboard/exams/<int:exam_id>/upload/',
    views.UploadExamStudentsView.as_view(),
    name='upload_exam_students'
    ),

    path(
    'dashboard/exams/<int:exam_id>/generate-seating/',
    views.GenerateSeatingView.as_view(),
    name='generate_seating'
    ),

    path(
    'dashboard/exams/<int:exam_id>/seating/',
    views.SeatingPlanView.as_view(),
    name='view_seating'
    ),

    path(
    'dashboard/exams/<int:exam_id>/report/',
    views.SeatingReportView.as_view(),
    name='seating_report'
)

]

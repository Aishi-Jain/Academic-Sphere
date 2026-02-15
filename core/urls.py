from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_redirect, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_redirect, name='dashboard'),

    path('dashboard/users/', views.UserListView.as_view(), name='user_list'),
    path('dashboard/users/add/', views.UserCreateView.as_view(), name='user_add'),
    
    path('dashboard/classrooms/', views.ClassroomListView.as_view(), name='classroom_list'),
    path('dashboard/classrooms/add/', views.ClassroomCreateView.as_view(), name='classroom_add'),
]

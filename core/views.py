from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .permissions import admin_required, faculty_required, student_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import User, Classroom, Circular
from .forms import UserForm, ClassroomForm, CircularForm
from .permissions import admin_required
from .models import Circular
from .forms import CircularForm
from django.views.generic import UpdateView, DeleteView
from .models import Exam, ExamStudent, SeatingPlan, RoomAllocation
from .forms import ExamForm, ExamStudentUploadForm

@login_required
def home_redirect(request):
    circulars = Circular.objects.all()
    return render(request, 'core/home.html', {'circulars': circulars})

    if request.user.role == 'ADMIN' or request.user.is_superuser:
        return render(request, 'core/admin_dashboard.html')

    elif request.user.role == 'FACULTY':
        return render(request, 'core/faculty_dashboard.html')

    elif request.user.role == 'STUDENT':
        return render(request, 'core/student_dashboard.html')

    else:
        return render(request, 'core/unauthorized.html')
    
def dashboard_redirect(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.role == 'ADMIN' or request.user.is_superuser:
        return render(request, 'core/admin_dashboard.html')

    elif request.user.role == 'FACULTY':
        return render(request, 'core/faculty_dashboard.html')

    elif request.user.role == 'STUDENT':
        return render(request, 'core/student_dashboard.html')

    else:
        return render(request, 'core/unauthorized.html')


    
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'core/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

class UserListView(ListView):
    model = User
    template_name = 'core/user_list.html'
    context_object_name = 'users'

    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN' or user.is_superuser:
            return User.objects.all()

        return User.objects.filter(department=user.department)

class UserCreateView(CreateView):
    model = User
    form_class = UserForm
    template_name = 'core/user_form.html'
    success_url = reverse_lazy('user_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
class UserUpdateView(UpdateView):
    model = User
    form_class = UserForm
    template_name = 'core/user_form.html'
    success_url = reverse_lazy('user_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
class UserDeleteView(DeleteView):
    model = User
    template_name = 'core/user_confirm_delete.html'
    success_url = reverse_lazy('user_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

class ClassroomListView(ListView):
    model = Classroom
    template_name = 'core/classroom_list.html'
    context_object_name = 'classrooms'

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

class ClassroomCreateView(CreateView):
    model = Classroom
    form_class = ClassroomForm
    template_name = 'core/classroom_form.html'
    success_url = reverse_lazy('classroom_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
class ClassroomUpdateView(UpdateView):
    model = Classroom
    form_class = ClassroomForm
    template_name = 'core/classroom_form.html'
    success_url = reverse_lazy('classroom_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
class ClassroomDeleteView(DeleteView):
    model = Classroom
    template_name = 'core/classroom_confirm_delete.html'
    success_url = reverse_lazy('classroom_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

class CircularListView(ListView):
    model = Circular
    template_name = 'core/circular_list.html'
    context_object_name = 'circulars'

    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN' or user.is_superuser:
            return Circular.objects.all()

        return Circular.objects.filter(
            department=user.department
        ) | Circular.objects.filter(is_global=True)

class CircularCreateView(CreateView):
    model = Circular
    form_class = CircularForm
    template_name = 'core/circular_form.html'
    success_url = reverse_lazy('circular_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
class CircularUpdateView(UpdateView):
    model = Circular
    form_class = CircularForm
    template_name = 'core/circular_form.html'
    success_url = reverse_lazy('circular_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
class CircularDeleteView(DeleteView):
    model = Circular
    template_name = 'core/circular_confirm_delete.html'
    success_url = reverse_lazy('circular_list')

    def dispatch(self, request, *args, **kwargs):
        if not (request.user.role == 'ADMIN' or request.user.is_superuser):
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

class ExamListView(ListView):
    model = Exam
    template_name = 'core/exam_list.html'
    context_object_name = 'exams'


class ExamCreateView(CreateView):
    model = Exam
    form_class = ExamForm
    template_name = 'core/exam_form.html'
    success_url = reverse_lazy('exam_list')
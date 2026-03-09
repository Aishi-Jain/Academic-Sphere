import csv
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .permissions import admin_required, faculty_required, student_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import View, ListView, CreateView
from django.urls import reverse_lazy
from .models import User, Classroom, Circular
from .forms import DepartmentForm, UserForm, ClassroomForm, CircularForm
from .permissions import admin_required
from .models import Circular
from .forms import CircularForm
from django.views.generic import UpdateView, DeleteView
from .models import Exam, ExamStudent, SeatingPlan, RoomAllocation, Department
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
    
class DepartmentListView(ListView):
    model = Department
    template_name = 'core/department_list.html'
    context_object_name = 'departments'


class DepartmentCreateView(CreateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'core/department_form.html'
    success_url = reverse_lazy('department_list')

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

class UploadExamStudentsView(View):

    template_name = 'core/upload_students.html'

    def get(self, request, exam_id):
        form = ExamStudentUploadForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request, exam_id):

        form = ExamStudentUploadForm(request.POST, request.FILES)

        if form.is_valid():

            exam = get_object_or_404(Exam, id=exam_id)
            ExamStudent.objects.filter(exam=exam).delete()

            csv_file = request.FILES['csv_file']

            decoded_file = csv_file.read().decode('utf-8').splitlines()
            reader = csv.reader(decoded_file)
            next(reader, None)

            for row in reader:
                roll_number = row[0]

                # Extract department code
                dept_code = roll_number[6:8]

                dept_map = {
                    "05": "CSE",
                    "66": "CSE (AIML)",
                    "67": "CSE (DS)",
                    "72": "AIDS",                    "04": "ECE",
                    "12": "IT",
                }

                dept_name = dept_map.get(dept_code)

                if dept_name:
                    department = Department.objects.get(code=dept_name)

                    ExamStudent.objects.create(
                        exam=exam,
                        roll_number=roll_number,
                        department=department
                    )

            messages.success(request, "Students uploaded successfully!")

        return redirect('exam_list')
    
class GenerateSeatingView(View):

    def get(self, request, exam_id):

        exam = get_object_or_404(Exam, id=exam_id)
        SeatingPlan.objects.filter(exam=exam).delete()
        RoomAllocation.objects.filter(exam=exam).delete()

        classrooms = list(Classroom.objects.all().order_by('room_no'))

        DEPT_ORDER = ["CSE", "CSM", "CSD", "ECE", "AIDS", "IT"]

        students = list(
            ExamStudent.objects.filter(exam=exam).order_by("roll_number")
        )

        # split regular vs LE
        regular = []
        le = []

        for s in students:
            if "Q95" in s.roll_number:
                le.append(s)
            else:
                regular.append(s)


        # group regular students by department
        dept = {
            "CSE": [],
            "CSM": [],
            "CSD": [],
            "ECE": [],
            "IT": [],
            "AIDS": []
        }

        for s in regular:
            code = s.department.code
            if code in dept:
                dept[code].append(s)


        # department pairing
        pairs = [
            ("CSE", "CSM"),
            ("CSD", "ECE"),
            ("IT", "AIDS")
        ]


        room_index = 0


        for d1, d2 in pairs:

            dept1 = dept[d1]
            dept2 = dept[d2]

            idx1 = 0
            idx2 = 0

            while idx1 < len(dept1) and idx2 < len(dept2):

                if room_index >= len(classrooms):
                    break

                room = classrooms[room_index]
                bench = 1

                while bench <= 30 and idx1 < len(dept1) and idx2 < len(dept2):

                    s1 = dept1[idx1]
                    s2 = dept2[idx2]

                    SeatingPlan.objects.create(
                        exam=exam,
                        classroom=room,
                        bench_number=bench,
                        roll_number=s1.roll_number
                    )

                    SeatingPlan.objects.create(
                        exam=exam,
                        classroom=room,
                        bench_number=bench,
                        roll_number=s2.roll_number
                    )

                    idx1 += 1
                    idx2 += 1
                    bench += 1

                room_index += 1

                room_index += 1

        le_group1 = []
        le_group2 = []

        for s in le:
            code = s.department.code

            if code in ["CSE", "CSM", "ECE"]:
                le_group1.append(s)
            else:
                le_group2.append(s)


        for group in [le_group1, le_group2]:

            if room_index >= len(classrooms):
                break

            room = classrooms[room_index]

            bench = 1

            for s in group:

                SeatingPlan.objects.create(
                    exam=exam,
                    classroom=room,
                    bench_number=bench,
                    roll_number=s.roll_number
                )

                bench += 1

                if bench > 30:
                    break

            room_index += 1

        messages.success(request, "Seating generated successfully")
        return redirect('exam_list')
        
class SeatingPlanView(View):

    template_name = 'core/seating_plan.html'

    def get(self, request, exam_id):

        exam = get_object_or_404(Exam, id=exam_id)

        seating = SeatingPlan.objects.filter(exam=exam).order_by(
            'classroom__room_no',
            'bench_number'
        )

        rooms = {}

        for seat in seating:

            room = seat.classroom.room_no
            bench = seat.bench_number

            rooms.setdefault(room, {})
            rooms[room].setdefault(bench, [])

            rooms[room][bench].append(seat.roll_number)

        context = {
            'exam': exam,
            'rooms': rooms
        }

        return render(request, self.template_name, context)

class SeatingReportView(View):

    template_name = "core/seating_report.html"

    def get(self, request, exam_id):

        exam = get_object_or_404(Exam, id=exam_id)

        report = []

        rooms = SeatingPlan.objects.filter(exam=exam).values_list(
            "classroom__room_no", flat=True
        ).distinct()


        for room in rooms:

            seats = SeatingPlan.objects.filter(
                exam=exam,
                classroom__room_no=room
            ).order_by("roll_number")

            dept_groups = {}

            for s in seats:

                roll = s.roll_number

                dept_code = roll[6:8]

                dept_map = {
                    "05": "CSE",
                    "66": "CSM",
                    "67": "CSD",
                    "04": "ECE",
                    "72": "AIDS",
                    "12": "IT"
                }

                dept = dept_map.get(dept_code, "UNKNOWN")

                dept_groups.setdefault(dept, []).append(roll)

            for dept, rolls in dept_groups.items():

                report.append({
                    "dept": dept,
                    "start": rolls[0],
                    "end": rolls[-1],
                    "count": len(rolls),
                    "room": room
                })

        return render(request, self.template_name, {
            "exam": exam,
            "report": report
        })
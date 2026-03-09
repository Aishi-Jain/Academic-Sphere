from django import forms
from .models import Exam, User, Classroom, Circular


class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'role', 'department']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

from .models import Department

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = '__all__'

class ClassroomForm(forms.ModelForm):
    class Meta:
        model = Classroom
        fields = ['room_no', 'capacity']

class CircularForm(forms.ModelForm):
    class Meta:
        model = Circular
        fields = '__all__'

class ExamForm(forms.ModelForm):
    class Meta:
        model = Exam 
        fields = '__all__'

class ExamStudentUploadForm(forms.Form):
    csv_file = forms.FileField()
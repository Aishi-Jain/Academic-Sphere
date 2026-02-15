from django.core.exceptions import PermissionDenied


def role_required(required_role):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied("Login required")

            if request.user.role != required_role:
                raise PermissionDenied("Unauthorized access")

            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def admin_required(view_func):
    return role_required('ADMIN')(view_func)


def faculty_required(view_func):
    return role_required('FACULTY')(view_func)


def student_required(view_func):
    return role_required('STUDENT')(view_func)

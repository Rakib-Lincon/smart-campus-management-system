
from django.shortcuts import render
from django.db.models import Q
from students.models import Student


def dashboard(request):

    total_students = Student.objects.count()

    query = request.GET.get('q', '').strip()

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query)
        )

    context = {
        'total_students': total_students,
        'students': students,
        'query': query,
    }

    return render(request, 'dashboard/dashboard.html', context)
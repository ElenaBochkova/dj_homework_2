from django.views.generic import ListView
from django.shortcuts import render

from .models import Student, Teacher


def students_list(request):
    template = 'school/students_list.html'
    context = {'context': Student.objects.all().order_by('group').prefetch_related('teachers')}

    return render(request, template, context)


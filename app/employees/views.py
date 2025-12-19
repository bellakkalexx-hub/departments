from django.shortcuts import render
from django.db.models import Count

from employees.models import Department, Employee


def department_tree_view(request):
    departments = Department.objects.all().annotate(
        employee_count=Count('employee')
    ).order_by('lft')

    return render(request, 'employees/tree.html', {
        'departments': departments,
    })


def department_employees_api(request, department_id):
    employees = Employee.objects.filter(
        department_id=department_id
    ).only(
        'first_name', 'second_name', 'third_name', 
        'position', 'date_of_employment', 'salary'
    ).order_by('second_name', 'first_name')

    return render(request, 'employees/employees_list.html', {
        'employees': employees,
    })

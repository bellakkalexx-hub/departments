from django.urls import path
from employees import views


app_name = 'employees'

urlpatterns = [
    path('departments/', views.department_tree_view, name='department_tree'),
    path('departments/<int:department_id>/employees/', views.department_employees_api, name='department_employees_api'),
]

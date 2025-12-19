import os
import sys
import django
import random
from datetime import datetime, timedelta
from decimal import Decimal


sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
django.setup()

from faker import Faker

from django.apps import apps
from django.core.management import execute_from_command_line
from employees.models import Department, Employee


fake = Faker('ru_RU')

def create_departments():
    Department.objects.all().delete()

    levels = {0: [], 1: [], 2: [], 3: [], 4: []}

    print("Создание корневых подразделений...")
    for i in range(3):
        name = f"Департамент {fake.word().title()}"
        dept = Department.objects.create(name=name, parent=None)
        levels[0].append(dept)
        print(f"  Создано: {dept.name}")

    level_counts = {1: 5, 2: 7, 3: 5, 4: 5}

    for level in range(1, 5):
        print(f"Создание подразделений уровня {level}...")
        parent_level = level - 1

        for i in range(level_counts[level]):
            if levels[parent_level]:
                parent = random.choice(levels[parent_level])
            else:
                parent = None

            prefixes = ["Отдел", "Управление", "Служба", "Бюро", "Сектор", "Группа"]
            name = f"{random.choice(prefixes)} {fake.word().title()}"

            dept = Department(name=name, parent=parent)
            dept.save()

            levels[level].append(dept)
            print(f"  Создано: {dept.get_full_path()}")

    print(f"Всего создано подразделений: {Department.objects.count()}")
    return levels


def create_employees(departments_by_level):

    Employee.objects.all().delete()

    all_departments = []
    for level in range(5):
        all_departments.extend(departments_by_level[level])

    total_employees = 50000
    dept_count = len(all_departments)
    employees_per_dept = total_employees // dept_count
    remainder = total_employees % dept_count

    print(f"Создание {total_employees} сотрудников...")
    print(f"По {employees_per_dept} сотрудников в каждом подразделении")

    positions = [
        "Менеджер", "Разработчик", "Аналитик", "Тестировщик", 
        "Дизайнер", "Архитектор", "Администратор", "Специалист",
        "Консультант", "Руководитель", "Эксперт", "Инженер"
    ]

    batch_size = 1000
    employees_batch = []

    for i, department in enumerate(all_departments):
        current_count = employees_per_dept + (1 if i < remainder else 0)

        print(f"  Подразделение '{department.name}': {current_count} сотрудников")

        for j in range(current_count):
            start_date = datetime(2022, 1, 1)
            end_date = datetime(2025, 1, 1)
            days_diff = (end_date - start_date).days
            random_days = random.randint(0, days_diff)
            hire_date = start_date + timedelta(days=random_days)

            salary = Decimal(random.randint(50000, 250000))

            employee = Employee(
                first_name=fake.first_name(),
                second_name=fake.last_name(),
                third_name=fake.middle_name(),
                position=random.choice(positions),
                date_of_employment=hire_date,
                salary=salary,
                department=department
            )

            employees_batch.append(employee)

            if len(employees_batch) >= batch_size:
                Employee.objects.bulk_create(employees_batch)
                employees_batch = []
                print(f"    Создано: {j+1}/{current_count} сотрудников")

    if employees_batch:
        Employee.objects.bulk_create(employees_batch)

    print(f"Всего создано сотрудников: {Employee.objects.count()}")


def main():
    print("Начало заполнения базы данных...")

    departments_by_level = create_departments()

    create_employees(departments_by_level)

    print("\nЗаполнение базы данных завершено!")
    print(f"Подразделений: {Department.objects.count()}")
    print(f"Сотрудников: {Employee.objects.count()}")


if __name__ == "__main__":
    main()

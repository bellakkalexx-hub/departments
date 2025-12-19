from django.contrib import admin

from mptt.admin import MPTTModelAdmin

from employees.models import Department, Employee


class DepartmentAdmin(MPTTModelAdmin):
    list_display = ['name', 'level_display']
    mptt_level_indent = 20

    def level_display(self, obj):
        return obj.level
    level_display.short_description = 'Уровень'

admin.site.register(Department, DepartmentAdmin)


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'department', 'position', 'salary']
    list_editable = ['position', 'salary']

    list_filter = ['department', 'position', 'salary']

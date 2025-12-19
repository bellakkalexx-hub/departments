from django.db import models
from django.core.exceptions import ValidationError

from mptt.models import MPTTModel, TreeForeignKey


class Department(MPTTModel):
    name = models.CharField(max_length=100, verbose_name='Подразделение')
    parent = TreeForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children',
        verbose_name='Родительское подразделение'
    )

    class MPTTMeta:
        order_insertion_by = ['name']
        max_depth = 4

    def clean(self):
        super().clean()
        if self.parent and self.parent.level >= 4:
            raise ValidationError(
                'Максимальная глубина вложенности - 5 уровней. '
                'Родительское подразделение уже находится на 5-м уровне.'
            )
        if self.pk and self.parent_id:
            max_depth = self.get_descendant_count()
            if self.parent.level + max_depth + 1 > 4:
                raise ValidationError(
                    'Перенос этого подразделения приведет к превышению '
                    'максимальной глубины вложенности (5 уровней).'
                )

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Подразделение'
        verbose_name_plural = 'Подразделения'

    def __str__(self):
        return self.get_full_path()

    def get_full_path(self):
        path = [self.name]
        curr_parent = self.parent
        while curr_parent:
            path.insert(0, curr_parent.name)
            curr_parent = curr_parent.parent
        return ' > '.join(path)


class Employee(models.Model):
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    second_name = models.CharField(max_length=100, verbose_name='Фамилия')
    third_name = models.CharField(max_length=100, verbose_name='Отчество')
    position = models.CharField(max_length=100, verbose_name='Должность')
    date_of_employment = models.DateField(verbose_name='Дата приёма на работу')
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Заработная плата')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name='Подразделение')

    class Meta:
        verbose_name = 'Сотрудника'
        verbose_name_plural = 'Сотрудники'
        ordering = ('second_name', 'first_name')

    def __str__(self) -> str:
        return ' '.join([self.second_name, self.first_name, self.third_name])

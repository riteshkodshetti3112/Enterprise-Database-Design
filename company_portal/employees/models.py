from datetime import date

from django.core.validators import MinValueValidator
from django.db import models

from departments.models import Department


class Employee(models.Model):
    """
    Module 1 - One-to-Many: Department -> Employee
    Module 2 - Constraints: unique employee_id, unique email,
               salary > 10000, joining_date <= today (CHECK)
    Module 3 - Indexes on employee_id, email, department_id, salary,
               joining_date
    """

    employee_id = models.CharField(
        max_length=20,
        unique=True,  # Module 2 - Unique Employee ID
    )
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(
        unique=True,  # Module 2 - Unique Email
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="employees",
    )
    salary = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(10000)],  # Module 2 - Salary > 10000
    )
    joining_date = models.DateField()

    class Meta:
        db_table = "employees"
        ordering = ["employee_id"]
        constraints = [
            models.CheckConstraint(
                check=models.Q(salary__gt=10000),
                name="salary_check",
            ),
            models.CheckConstraint(
                check=models.Q(joining_date__lte=date.today()),
                name="joining_date_not_in_future",
            ),
        ]
        indexes = [
            # Module 3 - Practical Task 2
            models.Index(fields=["employee_id"], name="idx_employee_employee_id"),
            models.Index(fields=["email"], name="idx_employee_email"),
            models.Index(fields=["department"], name="idx_employee_department"),
            models.Index(fields=["salary"], name="idx_employee_salary"),
            models.Index(fields=["joining_date"], name="idx_employee_joining_date"),
            # Module 3 - Multi-column index example
            models.Index(
                fields=["department", "salary"],
                name="idx_department_salary",
            ),
        ]

    def __str__(self):
        return f"{self.employee_id} - {self.first_name} {self.last_name}"

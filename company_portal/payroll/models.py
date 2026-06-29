from django.db import models

from employees.models import Employee


class Payroll(models.Model):
    """
    Module 1 - One-to-Many: Employee -> Payroll
    """

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="payroll_records",
    )
    month = models.DateField(help_text="Use the first day of the month, e.g. 2026-06-01")
    net_salary = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = "payroll"
        ordering = ["-month"]
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "month"],
                name="unique_payroll_per_employee_per_month",
            )
        ]
        indexes = [
            models.Index(fields=["employee"], name="idx_payroll_employee"),
            models.Index(fields=["month"], name="idx_payroll_month"),
        ]

    def __str__(self):
        return f"{self.employee.employee_id} - {self.month:%Y-%m}"

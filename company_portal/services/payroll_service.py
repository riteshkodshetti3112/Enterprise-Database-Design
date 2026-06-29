"""
Module 7/8: Salary Processing Service

Practical Task 6 requirements:
- Update Employee Salary
- Create Payroll Record
- Create Audit Log
- If any step fails, rollback the entire transaction

Uses django.db.transaction.atomic() so all three writes succeed together
or none of them are persisted.
"""

from datetime import date
from decimal import Decimal

from django.db import transaction

from attendance.models import Attendance  # noqa: F401  (placeholder import, optional use)
from employees.models import Employee
from payroll.models import Payroll


class AuditLog:
    """
    Minimal placeholder audit log model interface.

    Replace this with a real Django model, e.g.:

        class AuditLog(models.Model):
            employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
            action = models.CharField(max_length=255)
            created_at = models.DateTimeField(auto_now_add=True)
    """

    @staticmethod
    def create(employee: Employee, action: str):
        # Swap this out for AuditLog.objects.create(...) once the
        # real model exists.
        print(f"[AUDIT] {employee.employee_id}: {action}")


class SalaryProcessingError(Exception):
    """Raised when salary processing cannot complete successfully."""


def process_salary(employee_id: int, raise_amount: Decimal, month: date) -> Payroll:
    """
    Update an employee's salary, create the corresponding payroll record,
    and write an audit log entry — all inside a single atomic transaction.

    If any step raises an exception, every change made within this
    function is rolled back automatically.
    """
    with transaction.atomic():
        try:
            employee = Employee.objects.select_for_update().get(id=employee_id)
        except Employee.DoesNotExist as exc:
            raise SalaryProcessingError(f"Employee {employee_id} not found") from exc

        # 1. Update Employee Salary
        employee.salary = employee.salary + raise_amount
        employee.full_clean()  # enforces the salary > 10000 check at the app level too
        employee.save()

        # 2. Create Payroll Record
        payroll_record = Payroll.objects.create(
            employee=employee,
            month=month,
            net_salary=employee.salary,
        )

        # 3. Create Audit Log
        AuditLog.create(
            employee,
            action=f"Salary updated to {employee.salary} and payroll record "
            f"{payroll_record.id} created for {month:%Y-%m}",
        )

        return payroll_record

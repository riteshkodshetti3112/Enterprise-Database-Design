"""
Module 10: Query Optimization in Django ORM

Practical Task 8: optimize Employee List, Employee Details,
Department Reports, Payroll Reports. Compare query count and
response time before/after using select_related / prefetch_related /
values / values_list / annotate / aggregate.

Tip for comparing query counts: wrap calls in
`django.test.utils.CaptureQueriesContext(connection)` or use
django-debug-toolbar in a real running app.
"""

from django.db.models import Avg, Count, Sum

from departments.models import Department
from employees.models import Employee
from payroll.models import Payroll


# ---------------------------------------------------------------------
# Employee List
# ---------------------------------------------------------------------

def employee_list_unoptimized():
    """Naive version: triggers one extra query per employee to fetch department.name."""
    employees = Employee.objects.all()
    return [(e.employee_id, e.department.name) for e in employees]  # N+1 problem


def employee_list_optimized():
    """select_related() does a single SQL JOIN instead of N extra queries."""
    employees = Employee.objects.select_related("department").all()
    return [(e.employee_id, e.department.name) for e in employees]


def employee_list_values():
    """
    values() / values_list() skip model instantiation entirely when you
    only need specific columns - cheaper than full ORM objects.
    """
    return Employee.objects.values_list("employee_id", "department__name", "salary")


# ---------------------------------------------------------------------
# Employee Details (with related payroll + attendance)
# ---------------------------------------------------------------------

def employee_details(employee_id: str):
    """
    prefetch_related() for reverse FK relations (payroll_records,
    attendance_records) avoids a query-per-row when looping over them.
    """
    return (
        Employee.objects.select_related("department")
        .prefetch_related("payroll_records", "attendance_records")
        .get(employee_id=employee_id)
    )


# ---------------------------------------------------------------------
# Department Reports
# ---------------------------------------------------------------------

def department_reports():
    """
    annotate() pushes aggregation down to SQL (GROUP BY) instead of
    pulling all rows into Python and summing manually.
    """
    return Department.objects.annotate(
        total_employees=Count("employees"),
        avg_salary=Avg("employees__salary"),
    ).values("name", "total_employees", "avg_salary")


# ---------------------------------------------------------------------
# Payroll Reports
# ---------------------------------------------------------------------

def payroll_reports():
    return (
        Payroll.objects.values("month")
        .annotate(
            payslips_generated=Count("id"),
            total_paid=Sum("net_salary"),
        )
        .order_by("-month")
    )


def payroll_summary_aggregate():
    """aggregate() returns a single dict, not a queryset - good for totals/KPIs."""
    return Payroll.objects.aggregate(
        total_paid_all_time=Sum("net_salary"),
        average_payslip=Avg("net_salary"),
        total_payslips=Count("id"),
    )

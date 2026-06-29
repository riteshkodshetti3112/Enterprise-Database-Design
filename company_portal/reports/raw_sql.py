"""
Module 9: Raw SQL in Django

Practical Task 7: write raw SQL for top salary report, department
summary, monthly payroll report, attendance report.
"""

from django.db import connection

from employees.models import Employee


def top_salary_report(limit: int = 10):
    """Raw SQL via Employee.objects.raw()."""
    return Employee.objects.raw(
        """
        SELECT id, employee_id, first_name, last_name, salary
        FROM employees
        ORDER BY salary DESC
        LIMIT %s
        """,
        [limit],
    )


def department_summary():
    """
    Raw SQL via a plain cursor, returned as a list of dicts.
    Use this style when the result doesn't map to a single model.
    """
    sql = """
        SELECT
            d.name AS department_name,
            COUNT(e.id) AS total_employees,
            AVG(e.salary) AS avg_salary
        FROM departments d
        LEFT JOIN employees e ON d.id = e.department_id
        GROUP BY d.name
        ORDER BY d.name
    """
    with connection.cursor() as cursor:
        cursor.execute(sql)
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]


def monthly_payroll_report():
    sql = """
        SELECT
            month,
            COUNT(*) AS payslips_generated,
            SUM(net_salary) AS total_paid
        FROM payroll
        GROUP BY month
        ORDER BY month DESC
    """
    with connection.cursor() as cursor:
        cursor.execute(sql)
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]


def attendance_report():
    sql = """
        SELECT
            e.employee_id,
            e.first_name,
            e.last_name,
            DATE_TRUNC('month', a.date) AS month,
            COUNT(*) FILTER (WHERE a.status = 'PRESENT') AS days_present,
            COUNT(*) FILTER (WHERE a.status = 'ABSENT') AS days_absent
        FROM employees e
        JOIN attendance a ON e.id = a.employee_id
        GROUP BY e.employee_id, e.first_name, e.last_name,
                 DATE_TRUNC('month', a.date)
        ORDER BY e.employee_id, month
    """
    with connection.cursor() as cursor:
        cursor.execute(sql)
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

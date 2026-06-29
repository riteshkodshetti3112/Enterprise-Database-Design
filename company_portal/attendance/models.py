from django.db import models

from employees.models import Employee


class AttendanceStatus(models.TextChoices):
    PRESENT = "PRESENT", "Present"
    ABSENT = "ABSENT", "Absent"
    LEAVE = "LEAVE", "Leave"
    HALF_DAY = "HALF_DAY", "Half Day"


class Attendance(models.Model):
    """
    Module 1 - One-to-Many: Employee -> Attendance
    """

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="attendance_records",
    )
    date = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=AttendanceStatus.choices,
        default=AttendanceStatus.PRESENT,
    )

    class Meta:
        db_table = "attendance"
        ordering = ["-date"]
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "date"],
                name="unique_attendance_per_employee_per_day",
            )
        ]
        indexes = [
            models.Index(fields=["employee"], name="idx_attendance_employee"),
            models.Index(fields=["date"], name="idx_attendance_date"),
        ]

    def __str__(self):
        return f"{self.employee.employee_id} - {self.date} - {self.status}"

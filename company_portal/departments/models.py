from django.db import models


class Department(models.Model):
    """
    Module 1 - Normalized entity (3NF): department attributes live only
    here, not duplicated on Employee.
    """

    name = models.CharField(
        max_length=100,
        unique=True,  # Module 2 - Unique Constraint
    )

    class Meta:
        db_table = "departments"
        ordering = ["name"]

    def __str__(self):
        return self.name

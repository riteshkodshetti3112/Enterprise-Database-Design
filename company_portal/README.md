# Company Portal — HRMS Database Optimization Project

This project scaffolds the **Enterprise Database Design** learning path:
normalization, constraints, indexing, query optimization, joins,
transactions, raw SQL, Django ORM optimization, and backup/restore.

## Project Structure

```
company_portal/
│
├── employees/          # Employee app (models, services)
├── departments/         # Department app (models)
├── payroll/             # Payroll app (models)
├── attendance/          # Attendance app (models)
├── reports/             # Raw SQL report runners
│
├── sql/
│   ├── indexes.sql       # Module 3 — index creation
│   ├── reports.sql       # Module 5 & 9 — aggregation + raw SQL reports
│   └── backup.sql        # Module 11 — backup/restore notes
│
├── services/
│   └── payroll_service.py  # Module 8 — atomic salary processing
│
└── README.md
```

## How to Use This Scaffold

1. **Module 1 — Database Design**: see `employees/models.py`,
   `departments/models.py`, `payroll/models.py`, `attendance/models.py`
   for the normalized schema (1NF/2NF/3NF) and relationships.
2. **Module 2 — Constraints**: constraints (unique, check, not null) are
   defined directly on the models and mirrored in `sql/constraints.sql`.
3. **Module 3 — Indexing**: run `sql/indexes.sql` against your database,
   or use the `Meta.indexes` on each model.
4. **Module 4 — Query Optimization**: use `EXPLAIN ANALYZE` (examples in
   `sql/reports.sql`) to compare indexed vs non-indexed queries.
5. **Module 5 — Advanced SQL**: aggregation queries are in
   `sql/reports.sql`.
6. **Module 6 — Joins**: join-based report queries are in
   `sql/reports.sql` and replicated with the ORM in `reports/views.py`.
7. **Module 7/8 — Transactions**: see `services/payroll_service.py` for
   an atomic salary-processing example with rollback-on-failure.
8. **Module 9 — Raw SQL in Django**: see `reports/raw_sql.py`.
9. **Module 10 — ORM Optimization**: see `reports/views.py` for
   `select_related` / `prefetch_related` / `annotate` examples.
10. **Module 11 — Backup & Restore**: see `sql/backup.sql` and
    `scripts/backup.sh` / `scripts/restore.sh`.

## Setup

```bash
python -m venv venv
source venv/bin/activate          # On Windows: venv\Scripts\activate
pip install django psycopg2-binary
django-admin startproject company_portal .   # if you want a fresh Django project shell
```

Then add `employees`, `departments`, `payroll`, `attendance`, and `reports`
to `INSTALLED_APPS` in your `settings.py`, point `DATABASES` at PostgreSQL,
and run:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Opening in VS Code

Unzip this folder, then:

```bash
code company_portal
```

Recommended extensions: **Python**, **Django**, **SQLTools** (with the
PostgreSQL driver) for running the `.sql` files directly from the editor.

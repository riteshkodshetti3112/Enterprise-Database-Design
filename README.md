# Enterprise-Database-Design

A hands-on **Django + PostgreSQL** scaffold built to practice and demonstrate enterprise-grade database design concepts — from normalization and constraints to indexing, query optimization, transactions, raw SQL, ORM optimization, and backup/restore strategy.

The project simulates a real-world **HRMS (Human Resource Management System)** called **Company Portal**, covering Employees, Departments, Payroll, Attendance, and Reports.

## Repository Structure

```
Enterprise-Database-Design/
└── company_portal/
    ├── employees/        # Employee app (models)
    ├── departments/      # Department app (models)
    ├── payroll/          # Payroll app (models)
    ├── attendance/       # Attendance app (models)
    ├── reports/          # Raw SQL + ORM-based report views
    ├── services/
    │   └── payroll_service.py   # Atomic salary processing (transactions)
    ├── sql/
    │   ├── constraints.sql      # Unique / check / not-null constraints
    │   ├── indexes.sql          # Index creation for query optimization
    │   ├── reports.sql          # Aggregation & join-based report queries
    │   ├── transactions.sql     # Transaction examples
    │   └── backup.sql           # Backup/restore notes
    ├── scripts/
    │   ├── backup.sh            # Database backup script
    │   ├── restore.sh           # Database restore script
    │   └── BACKUP_DOCUMENTATION.md
    ├── requirements.txt
    └── README.md          # Detailed module-by-module guide
```

## Concepts Covered

This project maps directly to a database design learning path, module by module:

1. **Database Design** — Normalized schema (1NF/2NF/3NF) and relationships across `employees`, `departments`, `payroll`, and `attendance` models.
2. **Constraints** — Unique, check, and not-null constraints defined on Django models and mirrored in `sql/constraints.sql`.
3. **Indexing** — Index strategy in `sql/indexes.sql` and via Django `Meta.indexes`.
4. **Query Optimization** — `EXPLAIN ANALYZE` comparisons between indexed and non-indexed queries.
5. **Advanced SQL** — Aggregation queries in `sql/reports.sql`.
6. **Joins** — Join-based reporting queries, replicated both in raw SQL and via the Django ORM (`reports/views.py`).
7. **Transactions** — Atomic, rollback-safe salary processing in `services/payroll_service.py` and `sql/transactions.sql`.
8. **Raw SQL in Django** — Direct SQL execution via `reports/raw_sql.py`.
9. **ORM Optimization** — `select_related`, `prefetch_related`, and `annotate` usage in `reports/views.py`.
10. **Backup & Restore** — Backup/restore strategy in `sql/backup.sql` and shell scripts (`scripts/backup.sh`, `scripts/restore.sh`).

## Tech Stack

- **Python** with **Django** (>=5.0, <6.0)
- **PostgreSQL** (via `psycopg2-binary`)
- Raw SQL scripts for schema, indexing, constraints, and reporting

## Setup

```bash
git clone https://github.com/riteshkodshetti3112/Enterprise-Database-Design.git
cd Enterprise-Database-Design/company_portal

python -m venv venv
source venv/bin/activate          # On Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Add `employees`, `departments`, `payroll`, `attendance`, and `reports` to `INSTALLED_APPS` in your Django `settings.py`, configure `DATABASES` to point at your PostgreSQL instance, then run:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Running SQL Scripts

The `sql/` folder contains standalone scripts that can be run directly against PostgreSQL (e.g. via `psql` or an editor extension like SQLTools):

```bash
psql -U <user> -d <database> -f sql/constraints.sql
psql -U <user> -d <database> -f sql/indexes.sql
psql -U <user> -d <database> -f sql/reports.sql
```

## Backup & Restore

```bash
./scripts/backup.sh      # creates a database backup
./scripts/restore.sh     # restores from a backup
```

See `scripts/BACKUP_DOCUMENTATION.md` for full details.

## More Details

For a deeper, module-by-module walkthrough of the project, see the dedicated [`company_portal/README.md`](company_portal/README.md).

## Author

**Ritesh Kodshetti**

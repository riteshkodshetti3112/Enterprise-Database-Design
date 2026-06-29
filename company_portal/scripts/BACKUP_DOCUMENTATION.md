# Database Backup & Restore Documentation

## Module 11 — Practical Task 9

### Overview

This project uses PostgreSQL's plain-text `pg_dump` / `psql` workflow for
backup and restore. Scripts live in `scripts/backup.sh` and
`scripts/restore.sh`.

### Backup

```bash
chmod +x scripts/backup.sh
./scripts/backup.sh employee_management ./backups
```

This creates a timestamped file like:

```
backups/employee_management_20260629_140500.sql
```

and automatically deletes backups older than 7 days.

### Restore

```bash
chmod +x scripts/restore.sh
./scripts/restore.sh backups/employee_management_20260629_140500.sql employee_management
```

> **Warning:** restoring into a database that already has tables can
> cause conflicts (duplicate keys, existing objects). For a clean
> restore, restore into a fresh/empty database, or drop and recreate
> the target database first:
>
> ```bash
> dropdb employee_management
> createdb employee_management
> ./scripts/restore.sh backups/your_backup.sql employee_management
> ```

### Scheduling Daily Backups (cron)

Add a crontab entry to run the backup every night at 2 AM:

```cron
0 2 * * * /path/to/company_portal/scripts/backup.sh employee_management /path/to/company_portal/backups >> /path/to/company_portal/backups/backup.log 2>&1
```

### Alternative: Compressed Custom Format

For larger databases, prefer `pg_dump -Fc` (custom format), which is
compressed and allows selective/parallel restore:

```bash
pg_dump -Fc employee_management > backup.dump
pg_restore -d employee_management backup.dump
```

### Verifying a Backup

After backing up, sanity-check the file isn't empty/corrupt:

```bash
head -n 20 backups/employee_management_20260629_140500.sql
```

You should see standard `pg_dump` header comments (`-- PostgreSQL
database dump`) followed by `CREATE TABLE` / `COPY` statements.

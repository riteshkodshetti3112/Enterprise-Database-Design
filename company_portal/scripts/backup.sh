#!/usr/bin/env bash
# Module 11 - Practical Task 9: Daily Backup Script
#
# Usage:
#   ./scripts/backup.sh [database_name] [backup_dir]
#
# Defaults: database_name=employee_management, backup_dir=./backups

set -euo pipefail

DB_NAME="${1:-employee_management}"
BACKUP_DIR="${2:-./backups}"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
BACKUP_FILE="${BACKUP_DIR}/${DB_NAME}_${TIMESTAMP}.sql"

mkdir -p "${BACKUP_DIR}"

echo "Backing up database '${DB_NAME}' to ${BACKUP_FILE}..."
pg_dump "${DB_NAME}" > "${BACKUP_FILE}"

echo "Backup complete: ${BACKUP_FILE}"
echo "Size: $(du -h "${BACKUP_FILE}" | cut -f1)"

# Optional: keep only the last 7 daily backups
echo "Pruning backups older than 7 days in ${BACKUP_DIR}..."
find "${BACKUP_DIR}" -name "${DB_NAME}_*.sql" -mtime +7 -delete

echo "Done."

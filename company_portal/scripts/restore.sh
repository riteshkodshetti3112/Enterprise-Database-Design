#!/usr/bin/env bash
# Module 11 - Practical Task 9: Restore Script
#
# Usage:
#   ./scripts/restore.sh <backup_file.sql> [database_name]
#
# Defaults: database_name=employee_management

set -euo pipefail

BACKUP_FILE="${1:?Usage: ./scripts/restore.sh <backup_file.sql> [database_name]}"
DB_NAME="${2:-employee_management}"

if [ ! -f "${BACKUP_FILE}" ]; then
    echo "Error: backup file '${BACKUP_FILE}' not found."
    exit 1
fi

echo "Restoring '${BACKUP_FILE}' into database '${DB_NAME}'..."
psql "${DB_NAME}" < "${BACKUP_FILE}"

echo "Restore complete."

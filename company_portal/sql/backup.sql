-- Module 11: Database Backup & Restore
-- These are shell commands (run in a terminal, not psql), kept here
-- for reference alongside the other SQL files. See scripts/backup.sh
-- and scripts/restore.sh for runnable versions.

-- Backup:
--   pg_dump employee_management > backup.sql

-- Restore:
--   psql employee_management < backup.sql

-- Backup with timestamp (recommended for daily backups):
--   pg_dump employee_management > backup_$(date +%Y%m%d_%H%M%S).sql

-- Compressed custom-format backup (recommended for larger DBs):
--   pg_dump -Fc employee_management > backup.dump
--   pg_restore -d employee_management backup.dump

-- Module 3: Indexing
-- Practical Task 2: indexes on Employee ID, Email, Department,
-- Joining Date, Salary

CREATE INDEX idx_employee_employee_id ON employees(employee_id);
CREATE INDEX idx_employee_email ON employees(email);
CREATE INDEX idx_employee_department ON employees(department_id);
CREATE INDEX idx_employee_joining_date ON employees(joining_date);
CREATE INDEX idx_employee_salary ON employees(salary);

-- Multi-column index example
CREATE INDEX idx_department_salary ON employees(department_id, salary);

-- Payroll / Attendance lookups
CREATE INDEX idx_payroll_employee ON payroll(employee_id);
CREATE INDEX idx_payroll_month ON payroll(month);

CREATE INDEX idx_attendance_employee ON attendance(employee_id);
CREATE INDEX idx_attendance_date ON attendance(date);

-- ---------------------------------------------------------------------
-- Measuring performance before/after indexing (Practical Task 2):
--
-- 1. DROP an index, then run:
--    EXPLAIN ANALYZE SELECT * FROM employees WHERE email = 'someone@example.com';
-- 2. Re-create the index and re-run the same EXPLAIN ANALYZE query.
-- 3. Compare "Execution Time" and whether the plan switches from a
--    Seq Scan to an Index Scan.
-- ---------------------------------------------------------------------

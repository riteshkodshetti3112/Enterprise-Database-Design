-- Module 7: Transactions (ACID)
-- Atomicity, Consistency, Isolation, Durability

-- Successful transaction: give employee id=1 a raise
BEGIN;

UPDATE employees
SET salary = salary + 5000
WHERE id = 1;

COMMIT;


-- Rollback example: an invalid update is undone entirely
BEGIN;

UPDATE employees
SET salary = -1000
WHERE id = 1;

-- This would violate the salary_check constraint and fail,
-- but if you want to manually abandon the change instead:
ROLLBACK;


-- Multi-statement transaction example: salary change + payroll insert
-- must succeed or fail together (mirrors services/payroll_service.py)
BEGIN;

UPDATE employees
SET salary = salary + 5000
WHERE id = 1;

INSERT INTO payroll (employee_id, month, net_salary)
VALUES (1, DATE_TRUNC('month', CURRENT_DATE), 
        (SELECT salary FROM employees WHERE id = 1));

COMMIT;

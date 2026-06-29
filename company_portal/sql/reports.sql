-- =====================================================================
-- Module 4: Query Optimization (EXPLAIN / EXPLAIN ANALYZE)
-- =====================================================================

-- Basic plan
EXPLAIN
SELECT * FROM employees;

-- Plan + actual execution stats
EXPLAIN ANALYZE
SELECT * FROM employees
WHERE department_id = 1;

-- Practical Task 3: compare indexed vs non-indexed query
-- Run once with the index on department_id present, then DROP the index
-- and run again, recording Planning Time / Execution Time / Total Cost.
EXPLAIN ANALYZE
SELECT * FROM employees
WHERE department_id = 1
ORDER BY salary DESC;


-- =====================================================================
-- Module 5: Advanced SQL - Aggregation, GROUP BY, HAVING
-- =====================================================================

-- Practical Task 4 ------------------------------------------------------

-- Highest-paid employee
SELECT *
FROM employees
ORDER BY salary DESC
LIMIT 1;

-- Lowest-paid employee
SELECT *
FROM employees
ORDER BY salary ASC
LIMIT 1;

-- Average salary by department
SELECT department_id, AVG(salary) AS avg_salary
FROM employees
GROUP BY department_id;

-- Employees joined this year
SELECT *
FROM employees
WHERE EXTRACT(YEAR FROM joining_date) = EXTRACT(YEAR FROM CURRENT_DATE);

-- Top 10 highest salaries
SELECT *
FROM employees
ORDER BY salary DESC
LIMIT 10;

-- Total employees per department
SELECT department_id, COUNT(*) AS total_employees
FROM employees
GROUP BY department_id;

-- Departments with more than 20 employees
SELECT department_id, COUNT(*) AS total_employees
FROM employees
GROUP BY department_id
HAVING COUNT(*) > 20;

-- Employees with salary above their department average
SELECT e.*
FROM employees e
JOIN (
    SELECT department_id, AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_id
) dept_avg
ON e.department_id = dept_avg.department_id
WHERE e.salary > dept_avg.avg_salary;


-- =====================================================================
-- Module 6: Joins
-- =====================================================================

-- Practical Task 5 ------------------------------------------------------

-- Employee + Department (INNER JOIN)
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    d.name AS department_name
FROM employees e
INNER JOIN departments d
    ON e.department_id = d.id;

-- Employee + Payroll (LEFT JOIN, so employees with no payroll still show)
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    p.month,
    p.net_salary
FROM employees e
LEFT JOIN payroll p
    ON e.id = p.employee_id
ORDER BY e.employee_id, p.month DESC;

-- Employee + Attendance (LEFT JOIN)
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    a.date,
    a.status
FROM employees e
LEFT JOIN attendance a
    ON e.id = a.employee_id
ORDER BY e.employee_id, a.date DESC;


-- =====================================================================
-- Module 9: Raw SQL Reports
-- =====================================================================

-- Top salary report
SELECT employee_id, first_name, last_name, salary
FROM employees
ORDER BY salary DESC
LIMIT 10;

-- Department summary
SELECT
    d.name AS department_name,
    COUNT(e.id) AS total_employees,
    AVG(e.salary) AS avg_salary
FROM departments d
LEFT JOIN employees e
    ON d.id = e.department_id
GROUP BY d.name;

-- Monthly payroll report
SELECT
    p.month,
    COUNT(*) AS payslips_generated,
    SUM(p.net_salary) AS total_paid
FROM payroll p
GROUP BY p.month
ORDER BY p.month DESC;

-- Attendance report (per employee, per month, present-day count)
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    DATE_TRUNC('month', a.date) AS month,
    COUNT(*) FILTER (WHERE a.status = 'PRESENT') AS days_present,
    COUNT(*) FILTER (WHERE a.status = 'ABSENT') AS days_absent
FROM employees e
JOIN attendance a
    ON e.id = a.employee_id
GROUP BY e.employee_id, e.first_name, e.last_name, DATE_TRUNC('month', a.date)
ORDER BY e.employee_id, month;

-- Module 2: Database Constraints
-- Run against the employee_management database (or your configured DB name)

-- Primary Keys are assumed already defined via SERIAL/IDENTITY columns.

-- Foreign Keys -----------------------------------------------------------
ALTER TABLE employees
    ADD CONSTRAINT fk_employee_department
    FOREIGN KEY (department_id) REFERENCES departments(id);

ALTER TABLE payroll
    ADD CONSTRAINT fk_payroll_employee
    FOREIGN KEY (employee_id) REFERENCES employees(id);

ALTER TABLE attendance
    ADD CONSTRAINT fk_attendance_employee
    FOREIGN KEY (employee_id) REFERENCES employees(id);

-- Unique Constraints -------------------------------------------------------
ALTER TABLE employees
    ADD CONSTRAINT unique_employee_code UNIQUE (employee_id);

ALTER TABLE employees
    ADD CONSTRAINT unique_employee_email UNIQUE (email);

ALTER TABLE departments
    ADD CONSTRAINT unique_department_name UNIQUE (name);

-- NOT NULL -----------------------------------------------------------------
ALTER TABLE employees ALTER COLUMN employee_id SET NOT NULL;
ALTER TABLE employees ALTER COLUMN email SET NOT NULL;
ALTER TABLE employees ALTER COLUMN department_id SET NOT NULL;
ALTER TABLE employees ALTER COLUMN salary SET NOT NULL;
ALTER TABLE employees ALTER COLUMN joining_date SET NOT NULL;

-- CHECK Constraints ---------------------------------------------------------
ALTER TABLE employees
    ADD CONSTRAINT salary_check
    CHECK (salary >= 10000);

ALTER TABLE employees
    ADD CONSTRAINT joining_date_check
    CHECK (joining_date <= CURRENT_DATE);

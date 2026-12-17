SELECT employee_id,
       CASE WHEN salary IS NULL THEN 'REVIEW'
            WHEN salary > 55000 THEN 'A'
            ELSE 'B' END AS file_code
FROM payroll;

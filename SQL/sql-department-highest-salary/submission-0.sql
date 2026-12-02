-- Write your query below
with employee_rank as (
    select *, dense_rank() over(partition by department_id order by salary desc) as rk
    from employee 
)
select d.name as department, e.name as employee, e.salary 
from employee_rank as e
inner join department as d
on e.department_id = d.id
where e.rk = 1


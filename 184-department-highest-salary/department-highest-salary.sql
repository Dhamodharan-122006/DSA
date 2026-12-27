# Write your MySQL query statement below
select d.name as Department, e.name as Employee, e.salary as Salary
from Employee e
inner join Department d
on e.departmentID = d.id
inner join(
    select departmentID, max(salary) as max_salary from Employee
    group by departmentID
) as m
on e.departmentID = m.departmentID and e.salary = m.max_salary



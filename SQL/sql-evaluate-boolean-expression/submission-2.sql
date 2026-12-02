-- Write your query below
select e.*, 
case when e.operator = '<' and lv.value < rv.value then 'true'
     when e.operator = '>' and lv.value > rv.value then 'true' 
     when e.operator = '=' and lv.value = rv.value then 'true'
     else 'false' 
end as value
from expressions as e
left join variables as lv
on e.left_operand = lv.name 
left join variables as rv
on e.right_operand = rv.name
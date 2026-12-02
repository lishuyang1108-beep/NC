-- Write your query below
with cust_A as (
    select distinct customer_id
    from orders
    where product_name = 'A'
),
cust_B as (
    select distinct customer_id
    from orders 
    where product_name = 'B'
),
cust_C as (
    select distinct customer_id
    from orders
    where product_name = 'C'
)
select customer_id, customer_name
from customers
where customer_id in (select customer_id from cust_A) 
  and customer_id in (select customer_id from cust_B) 
  and customer_id not in (select customer_id from cust_C)
order by customer_name
-- Write your query below
with exam_max_score as (
    select *, max(score) over(partition by student_id order by score desc) as max_score
    from exam_results
),
max_exam as (
    select student_id, exam_id, max_score, row_number() over(partition by student_id order by exam_id asc) as row_num
    from exam_max_score
    where score = max_score
)
select student_id, exam_id, max_score as score
from max_exam
where row_num = 1
order by student_id asc


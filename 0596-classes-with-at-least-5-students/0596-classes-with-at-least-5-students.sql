# Write your MySQL query statement below
select sub.class from (select class,count(*) as con from courses group by class) as sub where sub.con>=5;
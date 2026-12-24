# Write your MySQL query statement below
select l.book_id,l.title,l.author,l.genre,l.publication_year,count(b.record_id) as current_borrowers
from library_books l
left join borrowing_records b
on l.book_id = b.book_id and b.return_date is null
group by 
    l.book_id,
    l.title,
    l.author,
    l.genre,
    l.publication_year,
    l.total_copies
having count(b.borrower_name) = l.total_copies
ORDER BY current_borrowers DESC, title asc;
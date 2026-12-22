import psycopg
from datetime import date , time

connection = psycopg.connect(
    host="localhost",
    dbname="smartlib",
    user="smartlib_user",
    password="smartlib_dev_123"
)
cursor=connection.cursor()
cursor.execute(""" 
    insert into tblstudents(student_id,student_name,class_name,section,roll_number)
    values
        (1,'Amit Sharma', '9', 'A', 101),
        (2,'Aarav Gupta', '9', 'A', 102),
        (3,'Ananya Singh', '9', 'A', 103),
        (4,'Rohan Verma', '9', 'B', 104),
        (5,'Priya Jain', '9', 'B', 105),
        (6,'Aditya Kumar', '8', 'A', 106),
        (7,'Kavya Mehta', '8', 'A', 107),
        (8,'Ishaan Agarwal', '8', 'B', 108),
        (9,'Diya Kapoor', '10', 'A', 109),
        (10,'Vivaan Joshi', '10', 'B', 110);
""")
cursor.execute("""
    insert into tblbooks(book_id,title,author,category,total_quantity,available_quantity)
    values
        (1,'The Jungle Book', 'Rudyard Kipling', 'Fiction', 5, 5),
        (2,'Harry Potter and the Philosopher''s Stone', 'J.K. Rowling', 'Fantasy', 3, 3),
        (3,'Wings of Fire', 'A.P.J. Abdul Kalam', 'Biography', 4, 4),
        (4,'Python for Beginners', 'John Smith', 'Technology', 2, 2),
        (5,'Introduction to Artificial Intelligence', 'David Kumar', 'Technology', 1, 1),
        (6,'Mathematics Made Easy', 'Rajesh Sharma', 'Mathematics', 3, 3),
        (7,'Amazing Science Experiments', 'Anita Verma', 'Science', 2, 2),
        (8,'Panchatantra Stories', 'Vishnu Sharma', 'Moral Stories', 4, 4),
        (9,'Indian Freedom Fighters', 'Amit Gupta', 'History', 1, 1),
        (10,'The Blue Umbrella', 'Ruskin Bond', 'Fiction', 2, 2),
        (11,'The Story of My Experiments with Truth', 'Mahatma Gandhi', 'Biography', 3, 3),
        (12,'English Grammar and Composition', 'Wren and Martin', 'Education', 5, 5);

""")
cursor.execute("""
    insert into tbltransactions(transaction_id,book_id,student_id,issue_date,due_date,return_date,fine,trans_status)
    values
        (1,1, 1, CURRENT_DATE - 5, CURRENT_DATE + 9,NULL, 0, 'ISSUED'),
        (2,2, 1, CURRENT_DATE - 20, CURRENT_DATE - 6,NULL, 0, 'ISSUED'),
        (3,3, 1, CURRENT_DATE - 1, CURRENT_DATE + 13,NULL, 0, 'ISSUED'),
        (4,5, 2, CURRENT_DATE - 18, CURRENT_DATE - 4,NULL, 0, 'ISSUED'),
        (5,9, 3, CURRENT_DATE - 15, CURRENT_DATE - 1,NULL, 0, 'ISSUED'),
        (6,4, 4, CURRENT_DATE - 7, CURRENT_DATE + 7,NULL, 0, 'ISSUED'),
        (7,4, 5, CURRENT_DATE - 10, CURRENT_DATE + 4,NULL, 0, 'ISSUED'),
        (8,6, 6, CURRENT_DATE - 14, CURRENT_DATE,NULL, 0, 'ISSUED'),
        (9,7, 7, CURRENT_DATE - 3, CURRENT_DATE + 11,NULL, 0, 'ISSUED'),
        (10,8, 8, CURRENT_DATE - 21, CURRENT_DATE - 7,NULL, 0, 'ISSUED');

""")
connection.commit()
cursor.execute("select*from tblstudents;")
cursor.execute("select*from tblbooks;")
cursor.execute("select*from tbltransactions;")
cursor.close()
connection.close()
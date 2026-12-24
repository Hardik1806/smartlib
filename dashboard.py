from database import get_connection
class Dashboard:
    def view_dashboard(self):
        print("----Library Dashboard-----")
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute("select count(distinct title) from tblbooks;")
        connection.commit()
        title_count=cursor.fetchall()
        print(f"Unique Book Titles: {title_count}")

        cursor.execute("select sum(total_quantity) from tblbooks;")
        total_copies=cursor.fetchall()
        print(f"Total Book Copies: {total_copies}")
        cursor.execute("select sum(available_quantity) from tblbooks;")
        avl_books=cursor.fetchall()
        print(f"Available Book Copies: {avl_books}")
        print(f"Issued Book Copies: {total_copies - avl_books}")
        cursor.execute("select count(student_id) from tblstudents;")
        reg_stu=cursor.fetchall()
        print(f"Registered Students: {reg_stu}")
        cursor.execute("select count(*) from tbltransactions where due_date<CURRENT_DATE;")
        over_due=cursor.fetchall()
        print(f"Overdue Books: {over_due}")
        cursor.execute("select sum(fine) from tbltransactions;")
        total_fine=cursor.fetchall()
        print(f"Total Fine Collected   : Rs.{total_fine}")



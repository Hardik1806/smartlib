from book_service import BookService
from student_service import StudentService
from dashboard import Dashboard

def main():
    book=BookService()
    student=StudentService()
    dashboard=Dashboard()
    print("---- SmartLib: Digital Library")
    print("1.  Add New Book")
    print("2.  View All Books")
    print("3.  Search Book")
    print("4.  Update Book")
    print("5.  Delete Book")
    print("6.  Register Student")
    print("7.  View Students")
    print("8.  Issue Book")
    print("9.  Return Book")
    print("10. View Issued Books")
    print("11. View Overdue Books")
    print("12. Student Borrowing History")
    print("13. Library Dashboard")
    print("0.  Exit")
    choice=int(input("please enter your choice: "))

    match choice: 
        case 1:
            book.add_book()
        case 2:
            book.view_books()
        case 3:
            book.search_book()
        case 4:
            book.update_book()
        case 5:
            book.delete_book()
        case 6:
            student.register_student()
        case 7:
            student.view_students()
        case 8:
            book.issue_book()
        case 9:
            book.return_book()
        case 10:
            book.view_issued()
        case 11:
            book.overdue_books()
        case 12:
            student.borrow_history()
        case 13:
            dashboard.view_dashboard()
        case 0:
            pass
        case _:
            print("invalid choice ")








    



main()
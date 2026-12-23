from database import get_connection 

class BookService:
    def view_books(self):
        connection=get_connection()
        cursor=connection.cursor()

        cursor.execute("select*from tblbooks;")
        for r in cursor.fetchall():
            print(r)

        cursor.close()
        connection.close()
    def add_book(self):
        book_id=int(input("please enter the book id"))
        title=input("please enter the title of the book")
        author=input("please enter the name of the author of the book")
        category=input("please enter the category of the book")
        quantity=int(input("please enter the number of books"))

        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(f"insert into tblbooks(book_id,title,author,category, totla_quantity,available_quantity) values({book_id},{title},{author},{category},{quantity},{quantity})")
        connection.commit()
        cursor.close()
        connection.close()
        print("book has been added successfully")

    def search_book(self):
        title=input("enter the title of the book you want to search")
        title_books=[]
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(f" select title from tblbooks;")
        title_books=cursor.fetchall()
        connection.commit()
        no_of_books=len(title_books)
        for i in range (no_of_books):
            if title_books[i]==title:
                print(f"{title}: book found")
            else:
                print(f"{title}: book not found")
        
        cursor.close()
        connection.close()

    def update_book(self):
        book_id=int(input("please enter the book id you want to update"))
        title=input("please enter the new title")
        author=input("please enter the name of the new author")
        category=input("please enter the updated category ")
        quantity=input("please enter the new quantity")

        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(f"""
        update tblbooks
        set title={title} , author={author},category={category},
        total_quantity={quantity},available_quantity={quantity}
        where book_id={book_id};
""")
        connection.commit()
        row_count=[]
        row_count=cursor.fetchall()
        if len(row_count==0):
            print("book was not updated")
        else:
            print("book has been updated successfully")
        cursor.close()
        connection.close()
    def delete_book(self):
        book_id=int(input("please enter the book id of the book you want to delete"))
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(f"""
        delete from tblbooks where book_id={book_id};
""")
        connection.commit()
        print("book has been deleted successfully")
        cursor.close()
        connection.close()
        


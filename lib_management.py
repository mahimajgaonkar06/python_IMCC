class LibraryBook:
    def __init__(self,book_id,title,author,price):
        self.book_id=book_id
        self.title=title
        self.author=author
        # private data member
        self.__price=price
    # getter method
    def get_price(self):
        return self.__price
    # setter method

    def set_price(self,val):
        self.__price=val
        
    def fine_calc(self,late_days):
        fine=late_days*10
        return fine
        
# displaying all the info
    def display(self):
        print("=========BOOK DETAILS=========")
        print("Book ID: ",self.book_id)
        print("Title: ",self.title)
        print("author: ",self.author)
        print("price: ",self.get_price())


# user inputs
book_id=int(input("enter book id: "))
title=input("enter book title: ")
author=input("who is the author")
price=int(input("enter the price of book: "))

# object creation
l1=LibraryBook(book_id,title,author,price)

# getter-setter
print("book's unupdated price: ",l1.get_price())
val=int(input("enter the new price of book: "))
l1.set_price(val)
print("final price of book: ",l1.get_price())


# displaying the data
l1.display()


# fine generation

late_days=int(input("no. of days you were late: "))

fine=l1.fine_calc(late_days)

print("you have fine of rupees: ",fine)
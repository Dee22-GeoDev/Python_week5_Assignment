# Activity 1
class book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author}, {self.pages} pages"
    def read(self):   
        return f"You start reading '{self.title}' by {self.author}."
class EBook(book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        self.file_size = file_size  

    def read(self):
        return f" You open the eBook '{self.title}' ({self.file_size}MB) on your device."

    def __str__(self):
        return f"{self.title} by {self.author}, {self.pages} pages, File size: {self.file_size}MB"
    def read(self):  
        return f"You start reading '{self.title}' by {self.author}."

my_book = book("Python Fundamentals", "Elon Musk", 250)
print(my_book)           
print(my_book.read())    
my_EBook = EBook("AI Revolution", "Bill Clinton", 1000, 20)
print(my_EBook)          
print(my_EBook.read())   
print(my_book)

 # Activity 2

class Vehicle:
    def move(self):
        return "This vehicle moves in some way."

class Car(Vehicle):
    def move(self):
        return "Driving on the road."

class Plane(Vehicle):
    def move(self):
        return "Flying in the sky."

class Boat(Vehicle):
    def move(self):
        return "Sailing on water."

class Bike(Vehicle):
    def move(self):
        return "Riding on two wheels."

vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    print(v.move())

    
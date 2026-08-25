class Book:
   
    total_books = 0

    def __init__(self, title, ISBN):
        self.title = title           
        self.__ISBN = ISBN           
        Book.total_books += 1        
    @property
    def ISBN(self):
        """Read-only property to access the private ISBN."""
        return self.__ISBN

    def display_info(self):
        """Display the book's title and ISBN."""
        print(f"Title: {self.title}")
        print(f"ISBN: {self.ISBN}")



book = Book("Python Programming", "9781234567890")

book.display_info()


print(f"Total Books: {Book.total_books}")

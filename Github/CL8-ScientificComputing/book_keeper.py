# YOUR CODE HERE
class Book():

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.read_status = False

    def print_info(self):
        print('Book: ' + self.title + ' by' + self.author)

    def get_title(self):
        return self.title


# YOUR CODE HERE
def print_titles(book_list):
    print('\n ---Book Titles---')
    for book in book_list:
        print(book.get_title())

def show_all_books(book_list):
    print('Listing All Books')
    for book in book_list:
        book.print_info()
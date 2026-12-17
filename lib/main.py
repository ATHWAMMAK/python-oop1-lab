from book import Book
from coffee import Coffee
 
 
def main():
    # Build a book and turn a page
    book = Book("Dune", 412)
    print(f"Book: {book.title} ({book.page_count} pages)")
    book.turn_page()
 
    # Build a coffee and tip for it (price goes up by 1)
    coffee = Coffee("Medium", 4)
    print(f"Coffee: {coffee.size}, price {coffee.price}")
    coffee.tip()
    print(f"Price after tip: {coffee.price}")
 
    # Validation checks: each should print an error message
    Book("Bad Book", "abc")
    Coffee("Huge", 3)
 
 
# Only run when executed directly (python main.py), not when imported
if __name__ == "__main__":
    main()
 
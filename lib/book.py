class Book:
    """A book that can be read online, one page at a time."""
 
    def __init__(self, title, page_count):
        # Both values are required; page_count goes through the property setter
        # below so it is validated on creation.
        self.title = title
        self.page_count = page_count
 
    @property
    def page_count(self):
        return self._page_count
 
    @page_count.setter
    def page_count(self, value):
        # Only accept integers; otherwise print a message and keep the old value.
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")
 
    def turn_page(self):
        """Simulate turning a page."""
        print("Flipping the page...wow, you read fast!")
 
        
class Coffee:
    """A coffee sold by the bookstore."""
 
    VALID_SIZES = ("Small", "Medium", "Large")
 
    def __init__(self, size, price):
        # Both values are required; size goes through the property setter
        # below so it is validated on creation.
        self.size = size
        self.price = price
 
    @property
    def size(self):
        return self._size
 
    @size.setter
    def size(self, value):
        # Only Small, Medium or Large are allowed; otherwise print a message.
        if value in Coffee.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")
 
    def tip(self):
        """Leave a tip: increases the price by 1."""
        print("This coffee is great, here’s a tip!")
        self.price += 1
 
class Space():
    def __init__(
            self, id, name, price, description, availability_start, availability_end, host_id, bookable):
        self.id = id
        self.name = name
        self.price = price
        self.description = description
        self.availability_start = availability_start
        self.availability_end = availability_end
        self.host_id = host_id
        self.bookable = bookable

    def __eq__(self, value):
        return self.__dict__ == value.__dict__

    def __repr__(self):
        return f"Space: {self.id}, {self.name}, {self.price}, {self.description}, {self.availability_start}, {self.availability_end}, {self.host_id}, {self.bookable}"
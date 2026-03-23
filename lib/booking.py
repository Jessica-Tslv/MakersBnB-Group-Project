class Booking():
    def __init__(
            self, id, space_id, user_id, check_in_date, check_out_date, confirmed):
        self.id = id
        self.space_id = space_id
        self.user_id = user_id
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.confirmed = confirmed

    def __eq__(self, value):
        return self.__dict__ == value.__dict__

    def __repr__(self):
        return f"Booking: {self.id}, {self.space_id}, {self.user_id}, {self.check_in_date}, {self.check_out_date}, {self.confirmed}"
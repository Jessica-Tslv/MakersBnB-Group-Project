from lib.booking import Booking
from lib.space import Space

class BookingRepository:
    def __init__(self, connection):
        self._connection = connection
        
    def find_by_space_id(self, space_id):
        rows = self._connection.execute(
            'SELECT * FROM bookings WHERE space_id = %s', [space_id]
        )
        bookings = []
        for row in rows:
            item = Booking(
                row["id"], 
                row["space_id"], 
                row["user_id"], 
                row["check_in_date"], 
                row["check_out_date"], 
                row["confirmed"]
            )
            bookings.append(item)
        return bookings
    
    def create(self, booking):
        self._connection.execute('INSERT INTO bookings(space_id, user_id, check_in_date, check_out_date, confirmed) VALUES (%s, %s, %s, %s, %s)',
                            [booking.space_id, booking.user_id, booking.check_in_date, booking.check_out_date, booking.confirmed])
        return None
    
    def list_all(self):
        rows = self._connection.execute('SELECT * FROM bookings')
        bookings = []
        for row in rows:
            item = Booking(row['id'], row['space_id'], row['user_id'], row['check_in_date'], row['check_out_date'], row['confirmed'])
            bookings.append(item)
        return bookings
    
    def find_requests_by_user_id(self, user_id):
        rows = self._connection.execute("SELECT * FROM bookings WHERE user_id = %s", [user_id])
        requests = []
        for row in rows:
            request = Booking(row['id'], row['space_id'], row['user_id'], row['check_in_date'], row['check_out_date'], row['confirmed'])
            requests.append(request)
        return requests
    
    # We have a duplicate function from up top --> find_by_space_id
    def find_booking_from_space(self, users_spaces):
            bookings = []
            for space in users_spaces:
                rows = self._connection.execute("SELECT * FROM bookings WHERE space_id = %s", [space.id])
                for row in rows:
                    item = Booking(row['id'], row['space_id'], row['user_id'], row['check_in_date'], row['check_out_date'], row['confirmed'])
                    bookings.append(item)   
            
            return bookings
    
    def deal_with_booking(self, action, booking_id):
        #(If host clicks confirm)
        if action == "confirm":
            self._connection.execute("UPDATE bookings SET confirmed = TRUE WHERE id = %s", [booking_id])
        elif action == "reject":
            self._connection.execute("UPDATE bookings SET confirmed = FALSE WHERE id = %s", [booking_id])

            print('DENIED')



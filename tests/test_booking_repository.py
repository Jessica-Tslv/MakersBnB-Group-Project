from lib.booking_repository import BookingRepository
from lib.booking import Booking
from lib.space_repository import SpaceRepository
from lib.space import Space

# Equality check was not working because we were comparting integers to decimals
# and string dates to datetime in the test
from datetime import date
from decimal import Decimal

def test_list_all(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = BookingRepository(db_connection)
    booking_list = repository.list_all()

    # Price and dates need to be casted to Decimal and a datetime object, to pass the EQ test
    assert booking_list == [
        Booking(1, 2, 1, date(2026, 4, 2), date(2026, 4, 5), None)
    ]

"""
test create_booking returns correct bookings
"""
def test_create_booking(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = BookingRepository(db_connection)
    booking = Booking(2, 1, 2, '2026-04-10', '2026-04-12', None)
    repository.create(booking)
    booking_list = repository.list_all()
    assert booking_list == [
        Booking(1, 2, 1, date(2026, 4, 2), date(2026, 4, 5), None),
        Booking(2, 1, 2, date(2026, 4, 10), date(2026, 4, 12), None)
    ]


"""
test find_by_space_id
"""
def test_find_by_space_id(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = BookingRepository(db_connection)
    booking = Booking(2, 2, 2, '2026-04-10', '2026-04-12', None)
    repository.create(booking)
    result = repository.find_by_space_id(2)

    assert result == [
        Booking(1, 2, 1, date(2026, 4, 2), date(2026, 4, 5), None),
        Booking(2, 2, 2, date(2026, 4, 10), date(2026, 4, 12), None)
    ]


"""
find requests (bookings) by user_id
"""
def test_find_requests_by_user_id(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = BookingRepository(db_connection)
    booking = Booking(2, 2, 1, '2026-04-10', '2026-04-12', None)
    repository.create(booking)
    result = repository.find_requests_by_user_id(1)
    assert result == [
        Booking(1, 2, 1, date(2026, 4, 2), date(2026, 4, 5), None),
        Booking(2, 2, 1, date(2026, 4, 10), date(2026, 4, 12), None)
    ]

"""
test deal_with_booking - confirm booking
"""
def test_deal_with_booking_confirm(db_connection):
    db_connection.seed('seeds/da' \
    'tabase.sql')
    repository = BookingRepository(db_connection)
    action = "confirm"
    booking_id = 1
    repository.deal_with_booking(action, booking_id)

    result = repository.list_all()
    assert result == [
        Booking(1, 2, 1, date(2026, 4, 2), date(2026, 4, 5), True),
    ]

"""
test deal_with_booking - reject booking
"""
def test_deal_with_booking_reject(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = BookingRepository(db_connection)
    action = "reject"
    booking_id = 1
    repository.deal_with_booking(action, booking_id)

    result = repository.list_all()
    assert result == [
        Booking(1, 2, 1, date(2026, 4, 2), date(2026, 4, 5), False),
    ]

"""
test find_booking_from_space - returns bookings after checking a list of spaces space.id
"""
def test_find_booking_from_space(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = BookingRepository(db_connection)
    space_repository = SpaceRepository(db_connection)
    space_repository.create(Space(3, 'Maisonette', Decimal('250.00'), 'top floor accomodation', date(2026, 4, 1), date(2026, 4, 30),  1, True))
    repository.create(Booking(2, 3, 2, date(2026, 4, 10), date(2026, 4, 12), None))
    repository.create(Booking(3, 3, 2, date(2026, 4, 15), date(2026, 4, 19), None))
    repository.create(Booking(4, 1, 2, date(2026, 4, 8), date(2026, 4, 9), None))
    spaces = space_repository.find_space_by_user_id(1)

    result = repository.find_booking_from_space(spaces)

    assert result == [
        Booking(4, 1, 2, date(2026, 4, 8), date(2026, 4, 9), None),
        Booking(2, 3, 2, date(2026, 4, 10), date(2026, 4, 12), None),
        Booking(3, 3, 2, date(2026, 4, 15), date(2026, 4, 19), None)
    ]
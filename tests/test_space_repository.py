from lib.space_repository import SpaceRepository
from lib.space import Space
from lib.booking import Booking

# Equality check was not working because we were comparting integers to decimals
# and string dates to datetime in the test
from datetime import date
from decimal import Decimal

"""
test list_all returns all spaces
"""
def test_list_all(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = SpaceRepository(db_connection)
    space_list = repository.list_all()

    # Price and dates need to be casted to Decimal and a datetime object, to pass the EQ test
    assert space_list == [
        Space(1,'Mansion', Decimal('500.00'), 'very nice mansion', date(2026, 4, 1), date(2026, 4, 30),  1, True),
        Space(2, 'Flat', Decimal('350.00'), 'very nice flat', date(2026, 4, 1), date(2026, 4, 30),  2, True)
    ]

def test_create_space(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = SpaceRepository(db_connection)
    space = Space(3, 'Maisonette', Decimal('250.00'), 'top floor accomodation', date(2026, 4, 1), date(2026, 4, 30),  2, True)
    repository.create(space)
    assert repository.list_all() == [
        Space(1,'Mansion', Decimal('500.00'), 'very nice mansion', date(2026, 4, 1), date(2026, 4, 30),  1, True),
        Space(2, 'Flat', Decimal('350.00'), 'very nice flat', date(2026, 4, 1), date(2026, 4, 30),  2, True),
        Space(3, 'Maisonette', Decimal('250.00'), 'top floor accomodation', date(2026, 4, 1), date(2026, 4, 30),  2, True)
    ]

def test_find_by_host_id(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = SpaceRepository(db_connection)
    result = repository.find_by_host_id(1)
    assert result ==  [Space(1,'Mansion', Decimal('500.00'), 'very nice mansion', date(2026, 4, 1), date(2026, 4, 30),  1, True)]


"""
test find_by_id (user_id) returns a single space object!
"""
def test_find_by_user_id(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = SpaceRepository(db_connection)
    result = repository.find_by_id(1)

    assert result == Space(1,'Mansion', Decimal('500.00'), 'very nice mansion', date(2026, 4, 1), date(2026, 4, 30),  1, True)


"""
test find_requested_spaces returns a single space
"""
def test_find_requested_space(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = SpaceRepository(db_connection)
    booking =  Booking(1, 2, 1, date(2026, 4, 2), date(2026, 4, 5), True)
    result = repository.find_requested_spaces(booking)

    assert result ==  Space(2, 'Flat', Decimal('350.00'), 'very nice flat', date(2026, 4, 1), date(2026, 4, 30),  2, True)


"""
test find_space_by_user_ud - returns a list of spaces where host_id matches logged in user_id
"""
def test_find_space_by_user_id(db_connection):
    db_connection.seed('seeds/database.sql')
    repository = SpaceRepository(db_connection)
    result = repository.find_space_by_user_id(1)

    assert result == [
        Space(1,'Mansion', Decimal('500.00'), 'very nice mansion', date(2026, 4, 1), date(2026, 4, 30),  1, True) 
    ]
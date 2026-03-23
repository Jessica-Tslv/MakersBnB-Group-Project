from lib.booking import Booking

"""
Test booking object inits
"""
def test_booking_contructs():
    booking = Booking(3, 4, 5, '2026-03-17', '2026-03-20', False)
    assert booking.id == 3
    assert booking.space_id == 4
    assert booking.user_id == 5
    assert booking.check_in_date == '2026-03-17'
    assert booking.check_out_date == '2026-03-20'
    assert booking.confirmed == False


"""
test booking object equality
"""
def test_booking_equality():
    booking1 = Booking(3, 4, 5, '2026-03-17', '2026-03-20', False)
    booking2 = Booking(3, 4, 5, '2026-03-17', '2026-03-20', False)

    assert booking1 == booking2

"""
Test booking object string format
"""
def test_booking_formating():
    booking = Booking(3, 4, 5, '2026-03-17', '2026-03-20', False)
    assert str(booking) == "Booking: 3, 4, 5, 2026-03-17, 2026-03-20, False"
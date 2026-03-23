from lib.space import Space

"""
Test space object inits
"""
def test_space_contructs():
    space = Space(1, 'test_space', 250, 'description', '2026-03-17', '2026-03-20', 1, True)
    assert space.id == 1
    assert space.name == 'test_space'
    assert space.price == 250
    assert space.description == 'description'
    assert space.availability_start == '2026-03-17'
    assert space.availability_end == '2026-03-20'
    assert space.host_id == 1
    assert space.bookable == True

"""
test space object equality
"""
def test_space_equality():
    space1 = Space(1, 'test_space', 250, 'description', '2026-03-17', '2026-03-20', 1, True)
    space2 = Space(1, 'test_space', 250, 'description', '2026-03-17', '2026-03-20', 1, True)

    assert space1 == space2

"""
Test space object string format
"""
def test_space_formating():
    space = Space(1, 'test_space', 250, 'description', '2026-03-17', '2026-03-20', 1, True)
    assert str(space) == "Space: 1, test_space, 250, description, 2026-03-17, 2026-03-20, 1, True"
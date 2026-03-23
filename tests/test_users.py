from lib.users import User

def test_user_constructs():
    user = User(1, "Test Name", "Test Email", "Test Password")
    assert user.id == 1
    assert user.name == "Test Name"
    assert user.email == "Test Email"
    assert user.password == "Test Password"

def test_users_format_nicely():
    user = User(1, "Test Name", "Test Email", "Test Password")
    assert str(user) == "USER: (1, Test Name, Test Email, Test Password)"

def test_users_are_equal():
    user1 = User(1, "Test Name", "Test Email", "Test Password")
    user2 = User(1, "Test Name", "Test Email", "Test Password")
    assert user1 == user2

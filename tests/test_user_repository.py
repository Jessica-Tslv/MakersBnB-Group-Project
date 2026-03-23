from lib.user_repository import UserRepository
from lib.users import User

"""
Test get all users
"""
def test_get_all_users(db_connection):
    db_connection.seed("seeds/database.sql")
    repository = UserRepository(db_connection)

    users = repository.all()

    assert users == [
        User(1, 'Jim', 'jim@gmail.com', 'hello1'),
        User(2, 'Alice', 'alice@hotmail.com', 'blahblah')
    ]


"""
test get a single user (using users email)
"""
def test_get_single_user(db_connection):

    db_connection.seed("seeds/database.sql")
    repository = UserRepository(db_connection)
    user = repository.find('alice@hotmail.com')
    assert user == User(2, 'Alice', 'alice@hotmail.com', 'blahblah')

"""
test creating a new user
"""
def test_user_create(db_connection):
    db_connection.seed("seeds/database.sql")
    repository = UserRepository(db_connection)
    user = User(None, "Jonny", "jonny@gmail.com", "jon123")
    repository.create(user)
    assert repository.all() == [
        User(1, "Jim", "jim@gmail.com", "hello1"),
        User(2, "Alice", "alice@hotmail.com", "blahblah"),
        User(3, "Jonny", "jonny@gmail.com", "jon123")
    ]
    

"""
testing validate, with an invalid user
"""
def test_validate_invalid_user(db_connection):
    db_connection.seed("seeds/database.sql")
    repository = UserRepository(db_connection)
    result = repository.validate("shakira@gmail.com", "hello5")
    assert result == False

"""
testing validate, with a valid user
"""
def test_validate_valid_user(db_connection):
    db_connection.seed("seeds/database.sql")
    repository = UserRepository(db_connection)
    user = User(None, "Shakira", "shakira@gmail.com", "hello5")
    repository.create(user)
    result = repository.validate("shakira@gmail.com", "hello5")
    size = len(repository.all())
    assert result == User(size, "Shakira", "shakira@gmail.com", "hello5")
    
"""
test user_exists - User cannot create a new account if email is in use 
"""
def test_emails_are_unique(db_connection):
    db_connection.seed("seeds/database.sql")
    repository = UserRepository(db_connection)
    user = User(3, "Jim", "jim@gmail.com", "hello1")
    if not repository.user_exist:
        repository.create(user)
    result = repository.all()
    assert result == [
        User(1, 'Jim', 'jim@gmail.com', 'hello1'),
        User(2, 'Alice', 'alice@hotmail.com', 'blahblah')
    ] 

"""
test find_by_id 
"""
def test_find_by_id(db_connection):
    db_connection.seed("seeds/database.sql")
    repository = UserRepository(db_connection)
    user = User(1, "Jim", "jim@gmail.com", "hello1")
    result = repository.find_by_id(user.id)

    assert result == user


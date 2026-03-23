from lib.users import User;

class UserRepository:

    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute('SELECT * FROM users')
        users = []
        for row in rows:
            item = User(row["id"], row["name"], row["email"], row["password"])
            users.append(item)
        return users
    
    # Not being used anywhere currently
    def find(self, email):
        rows = self._connection.execute(
            'SELECT * FROM users WHERE email = %s', [email]
        )
        row = rows[0]
        return User(row['id'], row["name"], row['email'], row['password'])
    
    def validate(self, email, password):
        rows = self._connection.execute(
            'SELECT * FROM users WHERE email = %s AND password = %s', [email, password]
        )
        if len(rows) == 0:
            return False
        else:
            row = rows[0]
            return User(row['id'], row["name"], row['email'], row['password'])
    
    def create(self, user):
        self._connection.execute('INSERT INTO users(name, email, password) VALUES (%s, %s ,%s)', [user.name, user.email, user.password])

        return None

    def user_exist(self, email):
        rows = self._connection.execute('SELECT * FROM users WHERE email = %s', [email])
        return len(rows) > 0
    

    # similar to find(), maybe can be refactored?
    def find_by_id(self, id):
        rows = self._connection.execute('SELECT * FROM users WHERE id = %s', [id])
        row = rows[0]
        return User(row['id'], row["name"], row['email'], row['password'])
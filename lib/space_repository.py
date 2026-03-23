from lib.space import Space

class SpaceRepository:
    def __init__(self, connection):
        self._connection = connection

    def list_all(self):
        rows = self._connection.execute('SELECT * FROM spaces')
        spaces = []
        for row in rows:
            item = Space(row['id'], row['name'], row['price'], row['description'], row['availability_start'], row['availability_end'], row['host_id'], row['bookable'])
            spaces.append(item)
        return spaces
    
    def create(self, space):
        self._connection.execute('INSERT INTO spaces (name, price, description, availability_start, availability_end, host_id, bookable) VALUES (%s, %s ,%s, %s, %s, %s, %s)', [space.name, space.price, space.description, space.availability_start, space.availability_end, space.host_id, space.bookable])
        return None
    

    def find_by_host_id(self, host_id):
        rows = self._connection.execute("SELECT * FROM spaces WHERE host_id = %s", [host_id])
        spaces = []
        for row in rows:
            space = Space(row["id"],row["name"],row["price"],row["description"],row["availability_start"],row["availability_end"],row["host_id"],row["bookable"])
            spaces.append(space)
        return spaces
    
    def find_by_id(self, id):
        rows = self._connection.execute("SELECT * FROM spaces WHERE id = %s", [id])
        row = rows[0]
        return Space(row["id"],row["name"],row["price"],row["description"],row["availability_start"],row["availability_end"],row["host_id"],row["bookable"])

    
    def find_requested_spaces(self, requests_made):
        rows = self._connection.execute('SELECT * FROM spaces WHERE id = %s', [requests_made.space_id])
        row = rows[0]
        return Space(row['id'], row['name'], row['price'], row['description'], row['availability_start'], row['availability_end'], row['host_id'], row['bookable'])

    
    def find_space_by_user_id(self, user_id):
        rows = self._connection.execute("SELECT * FROM spaces WHERE host_id = %s", [user_id])
        spaces = []
        for row in rows:
            space = Space(row["id"],row["name"],row["price"],row["description"],row["availability_start"],row["availability_end"],row["host_id"],row["bookable"])
            spaces.append(space)
        return spaces


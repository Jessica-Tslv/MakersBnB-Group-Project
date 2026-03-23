import os
from flask import Flask, request, render_template, redirect, session, url_for
from lib.database_connection import get_flask_database_connection
from lib.user_repository import UserRepository
from lib.users import User
from lib.space_repository import SpaceRepository
from lib.space import Space
from lib.booking import Booking
from lib.booking_repository import BookingRepository
from datetime import datetime, timedelta



# Create a new Flask app:

app = Flask(__name__)
app.secret_key = "user_id"


@app.route('/', methods=['GET'])
def get_index():
    return render_template('index.html')


@app.route('/login', methods=['GET'])
def get_login():
    message = request.args.get('msg')
    error = request.args.get('error')
    return render_template('login.html', msg=message, error=error)


@app.route('/userpage', methods=['GET'])
def userpage():
    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)
    # Can access more user information after this 
    # e.g user.email etc
    user = repository.find_by_id(session['user_id'])
    name = user.name.capitalize()
    return render_template('userpage.html', name=name)



#POST LOGIN WITH PARAMETERS
@app.route('/login', methods = ['POST'])
def post_login():
    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)
    email = request.form['email']
    password = request.form['password']
    result = repository.validate(email, password)
    if result:
        session['user_id'] = result.id
        return redirect(url_for('userpage'))
    else:
        return redirect(url_for('get_login', error="invalid_credentials"))

@app.route('/', methods=['POST'])
def post_signup():
    connection = get_flask_database_connection(app)
    repository = UserRepository(connection)
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']
    user = User(None, name, email, password)
    if not repository.user_exist(user.email):
        repository.create(user)
        return redirect(url_for('get_login', msg="Account created successfully. Please log in."))
    else:
        errors = "**Error email is already in use**"
        return render_template('/index.html', errors=errors)


# Spaces routes
@app.route('/spaces', methods =['GET'])
def get_spaces():
    connection = get_flask_database_connection(app)
    repository = SpaceRepository(connection)
    spaces = repository.list_all()
    return render_template('spaces.html', spaces=spaces)

# New space page
@app.route('/spaces/new', methods = ['GET'])
def new_space():
    return render_template("new_spaces.html")

# Add new space
@app.route("/spaces", methods=["POST"])
def create_space():
    connection = get_flask_database_connection(app)
    repository = SpaceRepository(connection)
    name = request.form['name']
    price = request.form['price']
    description = request.form['description']
    availability_start = request.form["availability_start"],
    availability_end = request.form["availability_end"]
    user_id = session['user_id']
    new_space = Space(None, name, price, description, availability_start, availability_end, user_id, True)
    repository.create(new_space)
    return redirect('/spaces')


@app.route('/spaces/<id>')
def get_single_space(id):
    connection = get_flask_database_connection(app)
    

    space_repo = SpaceRepository(connection)
    space = space_repo.find_by_id(id)
    
    booking_repo = BookingRepository(connection)
    bookings = booking_repo.find_by_space_id(id)
    
    unavailable_dates = []
    for b in bookings:
        current_date = b.check_in_date
        while current_date <= b.check_out_date:
            unavailable_dates.append(current_date.strftime('%Y-%m-%d'))
            current_date += timedelta(days=1)
            
    return render_template('show_space.html', space=space, unavailable_dates=unavailable_dates)


@app.route('/spaces/<id>/book', methods=["POST"])
def book_space(id):
    connection = get_flask_database_connection(app)
    repository = BookingRepository(connection)
    check_in_date = request.form['check_in_date']
    check_out_date = request.form['check_out_date']
    space_id = id
    user_id = session['user_id']
    new_booking = Booking(None, space_id, user_id, check_in_date, check_out_date, None) 
    repository.create(new_booking)
    print('SPACE BOOKED!')
    return redirect('/userpage')



@app.route('/spaces/your_spaces', methods=['GET'])
def get_list_of_my_spaces():
    connection = get_flask_database_connection(app)
    repository = SpaceRepository(connection)
    host_id = session['user_id']
    spaces = repository.find_by_host_id(host_id)
    return render_template('your_spaces.html', spaces=spaces)


#Getting all requests that you have made

@app.route('/requests', methods=['GET'])
def get_requests():
    connection = get_flask_database_connection(app)
    user_id = session['user_id']
    space_ids = []

    booking_repository = BookingRepository(connection)
    space_repository = SpaceRepository(connection)
    requests_made = booking_repository.find_requests_by_user_id(user_id)

    for requests in requests_made:
        space_details = space_repository.find_requested_spaces(requests)
        if space_details not in space_ids:
            space_ids.append(space_details)
    
    users_spaces = space_repository.find_space_by_user_id(user_id)

    received_bookings = booking_repository.find_booking_from_space(users_spaces)

    return render_template('requests.html', requests_made = requests_made, space_ids=space_ids, users_spaces=users_spaces, received_bookings=received_bookings)



#confirming or denying bookings

@app.route("/booking/<id>/respond", methods=["POST"])
def respond(id):
    connection = get_flask_database_connection(app)
    repository = BookingRepository(connection)
    action = request.form["action"]
    repository.deal_with_booking(action, id)
    return redirect('/requests')

if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
    
# Cornflakes group 🥣

This is our full-stack web app group project! It's inspired by Airbnb, built as part of the Makers Bootcamp. Users can sign up, list spaces, and request to book properties owned by other users.

---

## Features

* User authentication (sign up & login)
* List a new space with name, description, price, and availability
* View all available spaces
* Request to book a space for specific dates
* Host approval system for booking requests
* Prevent double bookings for confirmed stays

---

## User Stories / Recipe

### Authentication

>_*As a user
  So that I can use the platform
  I want to sign up for an account*_

>_*As a user
  So that I can access my account
  I want to log in with my credentials*_

---

### Spaces

>_*As a user
  So that I can rent out my property
  I want to list a new space*_

>_*As a user
  So that I can browse options
  I want to view all available spaces*_

>_*As a host
  So that I can manage my listings
  I want to see spaces I have listed*_

---

### Booking
>_*As a user
  So that I can stay somewhere
  I want to request to book a space*_

>_*As a host
  So that I can control my availability
  I want to approve or reject booking requests*_

>_* As a user
  So that I don’t get double-booked
  I want bookings to be blocked if dates overlap with confirmed bookings*_

---

## Tech Stack

* **Backend:** Python, Flask
* **Frontend:** HTML, CSS
* **Database:** PostgreSQL
* **Testing:** Pytest

---

## Database Design

### Users

* id
* name
* email
* password

### Spaces

* id
* name
* description
* price
* availability_start
* availability_end
* user_id (host)

### Bookings

* id
* space_id
* user_id (guest)
* check_in_date
* check_out_date
* confirmed 

---

## 🔄 Booking Flow

1. User can sign-up /login
2. User can access dashboard
3. User can list their own space
4. User can choose to book a space
5. Host can accept or reject a booking request


---

## ⚙️ Setup Instructions

### 1. Clone the repo

```bash
git clone <repo-url>
```

### 2. Create a virtual environment

```bash
python -m venv makersbnb-venv
source makersbnb-venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the database

```bash
createdb cornflake_airbnb
createdb cornflake_airbnb_test
python seed_dev_database
```

### 5. Run the app

```bash
python app.py
```

Visit: http://localhost:5001

---

## 🧪 Running Tests

```bash
pytest
```

---

## 📁 Project Structure

```
lib/
  booking.py
  booking_repository.py
  space.py
  space_repository.py
  user_repository.py

templates/
  index.html
  login.html
  spaces.html
  show_space.html

tests/
  test_*.py
```

---



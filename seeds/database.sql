DROP SEQUENCE IF EXISTS bookings_id_seq;
DROP TABLE IF EXISTS bookings;

DROP SEQUENCE IF EXISTS spaces_id_seq;
DROP TABLE IF EXISTS spaces;

DROP SEQUENCE IF EXISTS users_id_seq;
DROP TABLE IF EXISTS users;




CREATE SEQUENCE IF NOT EXISTS spaces_id_seq;
CREATE TABLE spaces (
  "id" serial primary key,
  "name" varchar(60),
  "price" decimal(12,2),
  "description" varchar(280),
  "availability_start" date,
  "availability_end" date,
  "host_id" integer,
  "bookable" boolean default TRUE
);


CREATE SEQUENCE IF NOT EXISTS users_id_seq;
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name TEXT,
  email TEXT,
  password TEXT
);



CREATE SEQUENCE IF NOT EXISTS bookings_id_seq;
CREATE TABLE bookings (
  id SERIAL PRIMARY KEY,
  space_id INT REFERENCES spaces(id),
  user_id INT REFERENCES users(id),
  check_in_date DATE,
  check_out_date DATE,
  confirmed boolean default Null
);
-- confirmed = None   # pending
-- confirmed = True   # accepted
-- confirmed = False  # rejected



INSERT INTO users (name, email, password) VALUES ('Jim', 'jim@gmail.com', 'hello1');
INSERT INTO users (name, email, password) VALUES ('Alice', 'alice@hotmail.com', 'blahblah');


INSERT INTO spaces (name, price, description, availability_start, availability_end, host_id, bookable) VALUES ('Mansion', 500, 'very nice mansion', '2026-04-01', '2026-04-30',  1, TRUE);
INSERT INTO spaces (name, price, description, availability_start, availability_end, host_id, bookable) VALUES ('Flat', 350, 'very nice flat', '2026-04-01', '2026-04-30',  2, TRUE);

INSERT INTO bookings(space_id, user_id, check_in_date, check_out_date, confirmed) VALUES (2, 1, '2026-04-02', '2026-04-05', NULL)



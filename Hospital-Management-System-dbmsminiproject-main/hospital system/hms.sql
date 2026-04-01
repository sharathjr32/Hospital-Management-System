-- Create departments table
CREATE TABLE departments (
  dept_id INT(11) NOT NULL PRIMARY KEY,
  dept_name VARCHAR(100) NOT NULL UNIQUE
);

-- Insert department data
INSERT INTO departments (dept_id, dept_name) VALUES
(101, 'Cardiology'),
(102, 'Dermatology'),
(103, 'Anesthesiology'),
(104, 'Endocrinology'),
(105, 'General Medicine'),
(106, 'Neurology'),
(107, 'Nephrology'),
(108, 'Psychiatry'),
(109, 'Pediatrics'),
(110, 'Pulmonology'),
(111, 'General Physician');

-- Create doctors table
CREATE TABLE doctors (
  doctor_id INT(11) NOT NULL AUTO_INCREMENT,
  email VARCHAR(50) NOT NULL,
  doctorname VARCHAR(50) NOT NULL,
  dept_id INT(11) NOT NULL,
  PRIMARY KEY (doctor_id),
  FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert doctors
INSERT INTO doctors (doctor_id, email, doctorname, dept_id) VALUES
(1, 'anjalihospital@gmail.com', 'Dr. Anjali Mehra', 101),
(2, 'ravihospital@gmail.com', 'Dr. Ravi Kapoor', 102),
(3, 'roberthospital@gmail.com', 'Dr. Robert Johnson', 103),
(4, 'sarahhospital@gmail.com', 'Dr. Sarah Brown', 104),
(5, 'williamhospital@gmail.com', 'Dr. William Taylor', 105),
(6, 'oliviahospital@gmail.com', 'Dr. Olivia White', 106),
(7, 'michaelhospital@gmail.com', 'Dr. Michael Green', 107),
(8, 'jessicahospital@gmail.com', 'Dr. Jessica Blue', 108),
(9, 'danielhospital@gmail.com', 'Dr. Daniel Black', 109),
(10, 'susanhospital@gmail.com', 'Dr. Susan Harris', 110),
(11, 'Meenahospital@gmail.com', 'Dr. Meena Thakur', 111);

-- Create patients table
CREATE TABLE patients (
  patient_id INT(11) NOT NULL AUTO_INCREMENT,
  email VARCHAR(50) NOT NULL,
  name VARCHAR(50) NOT NULL,
  gender VARCHAR(50) NOT NULL,
  slot VARCHAR(50) NOT NULL,
  disease VARCHAR(50) NOT NULL,
  time TIME NOT NULL,
  date DATE NOT NULL,
  phone_number VARCHAR(12) NOT NULL,
  dept_id INT(11) NOT NULL,
  PRIMARY KEY (patient_id),
  FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert patients
INSERT INTO patients (patient_id, email, name, gender, slot, disease, time, date, phone_number, dept_id) VALUES
(1, 'john.doe@gmail.com', 'John Doe', 'Male', 'Morning', 'Fever', '08:00:00', '2020-05-15', '9876543210', 101),
(2, 'alice.smith@gmail.com', 'Alice Smith', 'Female', 'Evening', 'Cold', '18:30:00', '2020-06-12', '9876543211', 102),
(3, 'michael.jones@gmail.com', 'Michael Jones', 'Male', 'Morning', 'Headache', '09:15:00', '2020-07-20', '9876543212', 103),
(4, 'emily.johnson@gmail.com', 'Emily Johnson', 'Female', 'Evening', 'Cough', '17:50:00', '2020-08-05', '9876543213', 104),
(5, 'james.brown@gmail.com', 'James Brown', 'Male', 'Morning', 'Fatigue', '08:45:00', '2020-09-18', '9876543214', 105),
(6, 'olivia.white@gmail.com', 'Olivia White', 'Female', 'Afternoon', 'Anxiety', '14:30:00', '2020-10-25', '9876543215', 106),
(7, 'michael.green@gmail.com', 'Michael Green', 'Male', 'Evening', 'Back Pain', '18:00:00', '2020-11-10', '9876543216', 107),
(8, 'jessica.blue@gmail.com', 'Jessica Blue', 'Female', 'Morning', 'Depression', '07:30:00', '2020-12-05', '9876543217', 108),
(9, 'daniel.black@gmail.com', 'Daniel Black', 'Male', 'Evening', 'Asthma', '17:00:00', '2020-12-20', '9876543218', 109),
(10, 'susan.harris@gmail.com', 'Susan Harris', 'Female', 'Afternoon', 'Shortness of breath', '14:00:00', '2020-12-30', '9876543219', 110);

-- Create user table
CREATE TABLE user (
  user_id INT(11) NOT NULL AUTO_INCREMENT,
  username VARCHAR(50) NOT NULL,
  usertype VARCHAR(50) NOT NULL,
  email VARCHAR(50) NOT NULL,
  password VARCHAR(1000) NOT NULL,
  PRIMARY KEY (user_id),
  UNIQUE KEY (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert users
INSERT INTO user (user_id, username, usertype, email, password) VALUES
(1, 'dranjali', 'Doctor', 'anjalihospital@gmail.com', 'pbkdf2:sha256:150000$xAKZCiJG$...'),
(2, 'dr.ravi', 'Doctor', 'ravihospital@gmail.com', 'pbkdf2:sha256:150000$X8KCXj0t$...'),
(3, 'dr.robert', 'Doctor', 'roberthospital@gmail.com', 'pbkdf2:sha256:150000$V7v5Er02$...'),
(4, 'dr.sarah', 'Doctor', 'sarahhospital@gmail.com', 'pbkdf2:sha256:150000$9axgR96b$...'),
(5, 'dr.william', 'Doctor', 'williamhospital@gmail.com', 'pbkdf2:sha256:150000$K76yRsqp$...'),
(6, 'dr.olivia', 'Doctor', 'oliviahospital@gmail.com', 'pbkdf2:sha256:150000$F8kWgjdS$...'),
(7, 'dr.michael', 'Doctor', 'michaelhospital@gmail.com', 'pbkdf2:sha256:150000$7WyrtVYx$...'),
(8, 'dr.jessica', 'Doctor', 'jessicahospital@gmail.com', 'pbkdf2:sha256:150000$8f3HYkLR$...'),
(9, 'dr.daniel', 'Doctor', 'danielhospital@gmail.com', 'pbkdf2:sha256:150000$9YErWzHh$...'),
(10, 'dr.susan', 'Doctor', 'susanhospital@gmail.com', 'pbkdf2:sha256:150000$5DZgFd94$...');

-- Create trigr table
CREATE TABLE trigr (
  tid INT(11) NOT NULL AUTO_INCREMENT,
  patient_id INT(11) NOT NULL,
  email VARCHAR(50) NOT NULL,
  name VARCHAR(50) NOT NULL,
  action VARCHAR(50) NOT NULL,
  timestamp DATETIME NOT NULL,
  PRIMARY KEY (tid),
  FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert trigger logs
INSERT INTO trigr (tid, patient_id, email, name, action, timestamp) VALUES
(1, 1, 'anjalihospital@gmail.com', 'John Doe', 'Patient Inserted', '2020-05-15 08:00:00'),
(2, 2, 'ravihospital@gmail.com', 'Alice Smith', 'Patient Inserted', '2020-06-12 18:30:00'),
(3, 3, 'roberthospital@gmail.com', 'Michael Jones', 'Patient Inserted', '2020-07-20 09:15:00'),
(4, 4, 'sarahhospital@gmail.com', 'Emily Johnson', 'Patient Inserted', '2020-08-05 17:50:00'),
(5, 5, 'williamhospital@gmail.com', 'James Brown', 'Patient Inserted', '2020-09-18 08:45:00'),
(6, 6, 'oliviahospital@gmail.com', 'Olivia White', 'Patient Inserted', '2020-10-25 14:30:00'),
(7, 7, 'michaelhospital@gmail.com', 'Michael Green', 'Patient Inserted', '2020-11-10 18:00:00'),
(8, 8, 'jessicahospital@gmail.com', 'Jessica Blue', 'Patient Inserted', '2020-12-05 07:30:00'),
(9, 9, 'danielhospital@gmail.com', 'Daniel Black', 'Patient Inserted', '2020-12-20 17:00:00'),
(10, 10, 'susanhospital@gmail.com', 'Susan Harris', 'Patient Inserted', '2020-12-30 14:00:00');

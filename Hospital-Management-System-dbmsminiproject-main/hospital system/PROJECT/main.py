from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin, login_user, logout_user, LoginManager, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.orm import joinedload
from datetime import date
import os

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "devkey")

# ---------------- DATABASE ----------------

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/MediCare'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'


# ---------------- MODELS ----------------

class User(UserMixin, db.Model):
    __tablename__ = 'user'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50))
    usertype = db.Column(db.String(50))
    email = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(1000))

    def get_id(self):
        return str(self.user_id)


class Departments(db.Model):
    __tablename__ = 'departments'

    dept_id = db.Column(db.Integer, primary_key=True)
    dept_name = db.Column(db.String(50), unique=True)


class Doctors(db.Model):
    __tablename__ = 'doctors'

    doctor_id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(50))
    doctorname = db.Column(db.String(50))

    dept_id = db.Column(db.Integer, db.ForeignKey('departments.dept_id'))
    department = db.relationship('Departments', backref=db.backref('doctors', lazy=True))


class Patients(db.Model):
    __tablename__ = 'patients'

    patient_id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(50))
    name = db.Column(db.String(50))
    gender = db.Column(db.String(50))
    slot = db.Column(db.String(50))
    disease = db.Column(db.String(50))
    time = db.Column(db.String(50))
    date = db.Column(db.String(50))

    dept_id = db.Column(db.Integer, db.ForeignKey('departments.dept_id'))
    phone_number = db.Column(db.String(50))

    dept = db.relationship('Departments', backref=db.backref('patients', lazy=True))


class ActivityLog(db.Model):
    __tablename__ = "activity_log"

    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.String(100))
    email = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime, default=db.func.now())


# ---------------- LOGIN MANAGER ----------------

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------------- HOME ----------------

@app.route('/')
def index():
    return render_template('index.html')

# ---------------- ABOUT ----------------

@app.route('/about')
def about():
    return render_template('about.html')

# ---------------- CONTACT ----------------

@app.route('/contact')
def contact():

    doctors = Doctors.query.options(joinedload(Doctors.department)).all()

    return render_template(
        "contact.html",
        doctors=doctors
    )


# ---------------- DASHBOARD ----------------

@app.route('/dashboard')
@login_required
def dashboard():

    if current_user.usertype != "Doctor":
        flash("Access denied", "danger")
        return redirect(url_for('index'))

    total_patients = Patients.query.count()

    today = str(date.today())
    today_bookings = Patients.query.filter_by(date=today).count()

    dept_stats = db.session.query(
        Departments.dept_name,
        db.func.count(Patients.patient_id)
    ).join(Patients).group_by(Departments.dept_name).all()

    return render_template(
        "dashboard.html",
        total_patients=total_patients,
        today_bookings=today_bookings,
        dept_stats=dept_stats
    )


# ---------------- DOCTORS ----------------

@app.route('/doctors')
@login_required
def doctors():

    if current_user.usertype != "Doctor":
        flash("Access denied", "danger")
        return redirect(url_for('index'))

    doctors = Doctors.query.options(joinedload(Doctors.department)).all()

    return render_template(
        'doctor.html',
        doctors=doctors
    )


# ---------------- PATIENT BOOKING ----------------

@app.route('/patients', methods=['GET', 'POST'])
@login_required
def patient():

    departments = Departments.query.all()

    if request.method == 'POST':

        email = request.form.get('email')
        name = request.form.get('name')
        gender = request.form.get('gender')
        slot = request.form.get('slot')
        disease = request.form.get('disease')
        time = request.form.get('time')
        datev = request.form.get('date')
        dept_id = int(request.form.get('dept_id'))
        phone_number = request.form.get('number')

        new_patient = Patients(
            email=email,
            name=name,
            gender=gender,
            slot=slot,
            disease=disease,
            time=time,
            date=datev,
            dept_id=dept_id,
            phone_number=phone_number
        )

        db.session.add(new_patient)

        log = ActivityLog(
            action="New Patient Booking",
            email=email
        )

        db.session.add(log)

        db.session.commit()

        flash("Booking Confirmed", "success")

        return redirect(url_for('patient'))

    return render_template(
        'patient.html',
        departments=departments
    )


# ---------------- PATIENT DETAILS ----------------

@app.route('/details')
@login_required
def details():

    if current_user.usertype != "Doctor":
        flash("Access denied", "danger")
        return redirect(url_for('index'))

    patients = Patients.query.options(joinedload(Patients.dept)).all()

    return render_template("details.html", patients=patients)


# ---------------- SEARCH ----------------

@app.route('/search', methods=['POST'])
def search():

    search_query = request.form.get('search')

    departments = Departments.query.filter(
        Departments.dept_name.ilike(f"%{search_query}%")
    ).all()

    doctors = []
    for dept in departments:
        doctors.extend(dept.doctors)

    return render_template(
        "search.html",
        query=search_query,
        doctors=doctors
    )


# ---------------- BOOKINGS ----------------

@app.route('/bookings')
@login_required
def bookings():

    page = request.args.get('page', 1, type=int)

    if current_user.usertype == "Doctor":

        bookings = Patients.query.options(joinedload(Patients.dept)).paginate(
            page=page,
            per_page=10
        )

    else:

        bookings = Patients.query.options(joinedload(Patients.dept))\
            .filter_by(email=current_user.email)\
            .paginate(page=page, per_page=10)

    return render_template(
        'bookings.html',
        bookings=bookings
    )


# ---------------- EDIT BOOKING ----------------

@app.route('/edit_booking/<int:pid>', methods=['GET', 'POST'])
@login_required
def edit_booking(pid):

    patient = Patients.query.get_or_404(pid)
    departments = Departments.query.all()

    if current_user.usertype == "Patient" and patient.email != current_user.email:
        flash("Unauthorized access", "danger")
        return redirect(url_for('bookings'))

    if request.method == 'POST':

        patient.name = request.form.get('name')
        patient.gender = request.form.get('gender')
        patient.slot = request.form.get('slot')
        patient.time = request.form.get('time')
        patient.date = request.form.get('date')
        patient.disease = request.form.get('disease')
        patient.dept_id = int(request.form.get('dept'))
        patient.phone_number = request.form.get('number')

        db.session.commit()

        flash("Booking updated successfully", "success")

        return redirect(url_for('bookings'))

    return render_template(
        'edit_booking.html',
        patient=patient,
        departments=departments
    )


# ---------------- DELETE BOOKING ----------------

@app.route('/delete_booking/<int:pid>')
@login_required
def delete_booking(pid):

    patient = Patients.query.get_or_404(pid)

    if current_user.usertype == "Patient" and patient.email != current_user.email:
        flash("Unauthorized action", "danger")
        return redirect(url_for('bookings'))

    db.session.delete(patient)
    db.session.commit()

    flash("Booking deleted successfully", "danger")

    return redirect(url_for('bookings'))


# ---------------- LOGIN ----------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            login_user(user)
            flash("Login successful", "success")

            if user.usertype == "Doctor":
                return redirect(url_for('dashboard'))
            else:
                return redirect(url_for('patient'))

        flash("Invalid credentials", "danger")

    return render_template('login.html')


# ---------------- SIGNUP ----------------

@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        username = request.form.get('username')
        usertype = request.form.get('usertype')
        email = request.form.get('email')
        password = request.form.get('password')

        if User.query.filter_by(email=email).first():

            flash("Email already registered", "warning")
            return redirect(url_for('login'))

        hashed = generate_password_hash(password)

        new_user = User(
            username=username,
            usertype=usertype,
            email=email,
            password=hashed
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Signup successful", "success")

        return redirect(url_for('login'))

    return render_template('signup.html')


# ---------------- LOGOUT ----------------

@app.route('/logout')
@login_required
def logout():

    logout_user()
    flash("Logged out successfully", "info")

    return redirect(url_for('login'))


# ---------------- RUN APP ----------------

if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)
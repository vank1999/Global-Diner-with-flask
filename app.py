import os
import random
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

# --- Configuration ---
app = Flask(__name__)
# Use SQLite database for simplicity in a demo/container environment
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///restaurant_bookings.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'a_super_secret_key_123')

db = SQLAlchemy(app)

# --- Database Model ---
class Booking(db.Model):
    """Database model for a table booking."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)
    people = db.Column(db.Integer, nullable=False)
    cuisine = db.Column(db.String(50), nullable=False)
    table_number = db.Column(db.Integer, nullable=True)

    def __repr__(self):
        return f'<Booking {self.id} for {self.name}>'

# --- Utility Functions ---

def get_table_number(num_people):
    """
    Simulates table assignment logic based on group size.
    For a real app, this would check against current bookings and available tables.
    """
    if num_people <= 2:
        # Tables 1-10 (Small)
        return random.randint(1, 10)
    elif num_people <= 4:
        # Tables 11-20 (Medium)
        return random.randint(11, 20)
    elif num_people <= 8:
        # Tables 21-30 (Large)
        return random.randint(21, 30)
    else:
        # Assume large party requires special accommodation
        return 99 # Special event room

# --- Routes ---

@app.route('/', methods=['GET', 'POST'])
def index():
    """Renders the landing page and handles the booking form submission."""
    if request.method == 'POST':
        try:
            # 1. Gather form data
            name = request.form['name']
            date_str = request.form['date']
            time_str = request.form['time']
            people = int(request.form['people'])
            cuisine = request.form['cuisine']

            # 2. Parse date and time strings into objects
            booking_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            booking_time = datetime.strptime(time_str, '%H:%M').time()
            
            # 3. Assign a table
            assigned_table = get_table_number(people)

            # 4. Create and save the new booking
            new_booking = Booking(
                name=name,
                date=booking_date,
                time=booking_time,
                people=people,
                cuisine=cuisine,
                table_number=assigned_table
            )
            
            db.session.add(new_booking)
            db.session.commit()

            # 5. Redirect to the success page
            return redirect(url_for('booking_success', booking_id=new_booking.id))

        except Exception as e:
            # Simple error handling for demonstration
            print(f"Booking Error: {e}")
            return render_template('index.html', error_message="Failed to process booking. Please check your inputs.", today=datetime.now().strftime('%Y-%m-%d'))

    # GET request
    return render_template('index.html', today=datetime.now().strftime('%Y-%m-%d'))

@app.route('/success/<int:booking_id>')
def booking_success(booking_id):
    """Displays the booking confirmation details."""
    booking = db.session.get(Booking, booking_id)
    
    if not booking:
        return "Booking not found", 404

    return render_template('booking_success.html', booking=booking)

# --- Initialization ---
with app.app_context():
    # Create database and tables if they don't exist
    db.create_all()

if __name__ == '__main__':
    # When running locally, use a specified port (e.g., 5000)
    app.run(host='0.0.0.0', port=5000, debug=True)

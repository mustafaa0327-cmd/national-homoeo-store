"""
National Homoeo Store, Raichur - Web Application
Built with Python Flask and SQLite.
"""

import os
import re
from datetime import datetime
from functools import wraps
from flask import (
    Flask, render_template, request, redirect, url_for,
    flash, session, abort
)
from dotenv import load_dotenv
from database import get_db_connection, init_database

# Load environment variables from .env if present
load_dotenv()

app = Flask(__name__)

# Security: Secret key for session management
app.secret_key = os.getenv('SECRET_KEY', 'default-dev-secret-key-change-in-env-file-12345')

# Staff credentials configured via environment variables
STAFF_USERNAME = os.getenv('STAFF_USERNAME', 'staff')
STAFF_PASSWORD = os.getenv('STAFF_PASSWORD', 'clinicStaff2026!')

# Ensure tables exist on startup
init_database()


def get_banner_image():
    """
    Checks the static/images folder for any user-provided clinic banner image.
    If none is found, falls back to the clean SVG banner placeholder.
    """
    images_dir = os.path.join(app.root_path, 'static', 'images')
    if os.path.exists(images_dir):
        files = os.listdir(images_dir)
        # Look for custom banner file
        for f in files:
            lower = f.lower()
            if 'banner' in lower and lower.endswith(('.jpg', '.jpeg', '.png', '.webp')) and not lower.endswith('.svg'):
                return f'images/{f}'
            if lower.endswith(('.jpg', '.jpeg', '.png', '.webp')):
                return f'images/{f}'
    return 'images/banner-placeholder.svg'


@app.context_processor
def inject_global_context():
    """
    Injects common clinic placeholders and banner paths into all templates.
    """
    banner_img = get_banner_image()
    # Check if a custom image was detected or using the SVG placeholder
    has_custom_banner = not banner_img.endswith('.svg')

    # Verified Clinic Information
    clinic_info = {
        'store_name': 'National Homoeo Store',
        'location': 'Raichur, Karnataka',
        'doctor_name': 'Dr. Md Wajid Ali Junedi',
        'doctor_name_placeholder': 'Dr. Md Wajid Ali Junedi',
        'doctor_qualifications': 'Consulting Homoeopath',
        'phone_placeholder': '+91 97411 71070',
        'phone_clean': '9741171070',
        'address_placeholder': 'Beside Jamiya Masjid, Jail Road, Raichur - 584101, Karnataka',
        'opening_hours_placeholder': 'Mon - Sat: 10:00 AM - 1:30 PM, 5:30 PM - 9:00 PM',
        'email_placeholder': '[clinic@example.com - To be provided]',
        'has_custom_banner': has_custom_banner,
        'banner_image': banner_img,
        'using_default_password': os.getenv('STAFF_PASSWORD') is None
    }
    return {'clinic': clinic_info}


def login_required(f):
    """Decorator to protect staff-only routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('staff_logged_in'):
            flash('Please log in with staff credentials to access this private page.', 'warning')
            return redirect(url_for('staff_login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function


# -------------------------------------------------------------
# Public Routes
# -------------------------------------------------------------

@app.route('/')
def index():
    """Homepage: Welcoming hero banner, clinic overview, services, and contact info."""
    return render_template('index.html')


@app.route('/appointment', methods=['GET', 'POST'])
def appointment():
    """
    Appointment Request Page.
    Collects patient details and saves them as 'Pending'.
    Displays a clear notice that bookings require staff verification.
    """
    if request.method == 'POST':
        patient_name = request.form.get('patient_name', '').strip()
        phone = request.form.get('phone', '').strip()
        preferred_date = request.form.get('preferred_date', '').strip()
        preferred_time = request.form.get('preferred_time', '').strip()
        message = request.form.get('message', '').strip()

        # Basic form validation
        errors = []
        if not patient_name or len(patient_name) < 2:
            errors.append('Please provide a valid patient name (at least 2 characters).')
        
        # Clean phone check (digits, plus, spaces, dashes)
        clean_phone = re.sub(r'[^\d+]', '', phone)
        if not phone or len(clean_phone) < 7:
            errors.append('Please provide a valid phone number so clinic staff can reach you.')

        if not preferred_date:
            errors.append('Please select your preferred consultation date.')

        if not preferred_time:
            errors.append('Please select your preferred time slot.')

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('appointment.html', form_data=request.form)

        # Save to SQLite database
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO appointments (patient_name, phone, preferred_date, preferred_time, message, status)
                VALUES (?, ?, ?, ?, ?, 'Pending')
            """, (patient_name, phone, preferred_date, preferred_time, message))
            conn.commit()
            conn.close()

            flash(
                "Appointment Request Received! Our clinic staff will review your preferred slot and phone you to confirm your consultation. Please note that appointments are NOT confirmed until approved by staff.",
                "success"
            )
            return render_template('appointment.html', submission_success=True, patient_name=patient_name)
        except Exception as e:
            flash(f"An error occurred while saving your request: {e}. Please contact the clinic directly.", "danger")
            return render_template('appointment.html', form_data=request.form)

    return render_template('appointment.html')


@app.route('/medicines')
def medicines():
    """
    Medicine Catalogue Page.
    Allows searching and filtering homeopathic medicines by name and category.
    Only shows factual, clinic-approved details.
    """
    search_query = request.args.get('q', '').strip()
    selected_category = request.args.get('category', '').strip()

    conn = get_db_connection()
    cursor = conn.cursor()

    # Get all distinct categories for filter buttons
    cursor.execute("SELECT DISTINCT category FROM medicines ORDER BY category ASC")
    categories = [row['category'] for row in cursor.fetchall()]

    # Query medicines with optional search and category filters
    query = "SELECT * FROM medicines WHERE 1=1"
    params = []

    if search_query:
        query += " AND (name LIKE ? OR description LIKE ?)"
        params.extend([f"%{search_query}%", f"%{search_query}%"])

    if selected_category:
        query += " AND category = ?"
        params.append(selected_category)

    query += " ORDER BY name ASC"
    cursor.execute(query, params)
    medicine_list = cursor.fetchall()
    conn.close()

    return render_template(
        'medicines.html',
        medicines=medicine_list,
        categories=categories,
        search_query=search_query,
        selected_category=selected_category
    )


@app.route('/medicine-enquiry', methods=['POST'])
def medicine_enquiry():
    """
    Handles inquiries about medicine availability.
    Saves inquiry to SQLite database privately.
    """
    visitor_name = request.form.get('visitor_name', '').strip()
    phone = request.form.get('phone', '').strip()
    medicine_name = request.form.get('medicine_name', '').strip()
    message = request.form.get('message', '').strip()

    if not visitor_name or not phone or not medicine_name:
        flash('Please fill in your name, contact phone number, and medicine name.', 'danger')
        return redirect(url_for('medicines'))

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO medicine_enquiries (visitor_name, phone, medicine_name, message, status)
            VALUES (?, ?, ?, ?, 'New')
        """, (visitor_name, phone, medicine_name, message))
        conn.commit()
        conn.close()

        flash(
            f"Enquiry sent for '{medicine_name}'! The National Homoeo Store staff will check stock availability and get back to you shortly.",
            "success"
        )
    except Exception as e:
        flash(f"Could not submit inquiry: {e}. Please contact the store directly.", "danger")

    return redirect(url_for('medicines'))


# -------------------------------------------------------------
# Staff Portal Routes (Private, Password-Protected)
# -------------------------------------------------------------

@app.route('/staff/login', methods=['GET', 'POST'])
def staff_login():
    """Staff authentication page."""
    if session.get('staff_logged_in'):
        return redirect(url_for('staff_dashboard'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        # Compare with environment variable credentials
        if username == STAFF_USERNAME and password == STAFF_PASSWORD:
            session['staff_logged_in'] = True
            session['staff_username'] = username
            flash('Logged in successfully to Clinic Staff Dashboard.', 'success')
            next_url = request.args.get('next') or url_for('staff_dashboard')
            return redirect(next_url)
        else:
            flash('Invalid username or password. Please verify your staff credentials.', 'danger')

    return render_template('staff_login.html')


@app.route('/staff/logout')
def staff_logout():
    """Logs out staff user and clears session."""
    session.clear()
    flash('You have been logged out of the staff portal.', 'info')
    return redirect(url_for('staff_login'))


@app.route('/staff/dashboard')
@login_required
def staff_dashboard():
    """
    Private Staff Dashboard.
    Displays:
    1. Appointment requests with status (Pending, Approved, Cancelled)
    2. Medicine availability enquiries (New, Contacted, Completed)
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appointments ORDER BY created_at DESC")
    appointments = cursor.fetchall()

    cursor.execute("SELECT * FROM medicine_enquiries ORDER BY created_at DESC")
    enquiries = cursor.fetchall()

    conn.close()

    return render_template(
        'staff_dashboard.html',
        appointments=appointments,
        enquiries=enquiries
    )


@app.route('/staff/appointment/<int:appointment_id>/status', methods=['POST'])
@login_required
def update_appointment_status(appointment_id):
    """Updates appointment request status: Pending, Approved, Cancelled."""
    new_status = request.form.get('status')
    allowed_statuses = ['Pending', 'Approved', 'Cancelled']

    if new_status in allowed_statuses:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE appointments SET status = ? WHERE id = ?", (new_status, appointment_id))
        conn.commit()
        conn.close()
        flash(f'Appointment #{appointment_id} status updated to "{new_status}".', 'success')
    else:
        flash('Invalid status value provided.', 'danger')

    return redirect(url_for('staff_dashboard'))


@app.route('/staff/enquiry/<int:enquiry_id>/status', methods=['POST'])
@login_required
def update_enquiry_status(enquiry_id):
    """Updates medicine enquiry status: New, Contacted, Completed."""
    new_status = request.form.get('status')
    allowed_statuses = ['New', 'Contacted', 'Completed']

    if new_status in allowed_statuses:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE medicine_enquiries SET status = ? WHERE id = ?", (new_status, enquiry_id))
        conn.commit()
        conn.close()
        flash(f'Medicine enquiry #{enquiry_id} status updated to "{new_status}".', 'success')
    else:
        flash('Invalid status value provided.', 'danger')

    return redirect(url_for('staff_dashboard'))


# -------------------------------------------------------------
# Main Entry Point
# -------------------------------------------------------------

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5050))
    print("=" * 65)
    print(" Starting National Homoeo Store, Raichur - Local Web Server")
    print(f" Access the website in your browser at: http://127.0.0.1:{port}")
    print(f" Staff portal is at: http://127.0.0.1:{port}/staff/login")
    if os.getenv('STAFF_PASSWORD') is None:
        print(" [NOTE] Default staff password active: 'clinicStaff2026!'")
        print(" To customize, set STAFF_PASSWORD in your .env file.")
    print("=" * 65)
    host = os.getenv('HOST', '0.0.0.0')
    app.run(debug=True, host=host, port=port)

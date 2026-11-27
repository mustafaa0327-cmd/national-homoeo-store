"""
Automated smoke test for National Homoeo Store web application.
"""
import pytest
from app import app
from database import get_db_connection

def test_home_page():
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200
    assert b"National Homoeo Store" in response.data
    assert b"Raichur" in response.data
    assert b"Request an Appointment" in response.data
    assert b"Browse Medicines" in response.data

def test_appointment_submission():
    tester = app.test_client()
    # Test valid submission
    response = tester.post('/appointment', data={
        'patient_name': 'Test Patient',
        'phone': '9876543210',
        'preferred_date': '2026-12-01',
        'preferred_time': 'Morning: 10:30 AM - 11:30 AM',
        'message': 'Routine homoeopathic wellness consultation.'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Appointment Request Received" in response.data

def test_medicine_catalogue_and_search():
    tester = app.test_client()
    response = tester.get('/medicines?q=Arnica')
    assert response.status_code == 200
    assert b"Arnica Montana" in response.data

    # Category filter
    response_cat = tester.get('/medicines?category=Biochemic+Salts')
    assert response_cat.status_code == 200
    assert b"Calcarea Phosphorica" in response_cat.data

def test_medicine_enquiry_submission():
    tester = app.test_client()
    response = tester.post('/medicine-enquiry', data={
        'visitor_name': 'Test Enquirer',
        'phone': '9123456789',
        'medicine_name': 'Arnica Montana',
        'message': 'Need 30ml 200C bottle'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Enquiry sent" in response.data

def test_staff_protection_and_login():
    tester = app.test_client()
    # Unauthenticated access to dashboard should redirect to login
    response = tester.get('/staff/dashboard', follow_redirects=True)
    assert response.status_code == 200
    assert b"Staff Authentication" in response.data

    # Successful login
    login_res = tester.post('/staff/login', data={
        'username': 'staff',
        'password': 'clinicStaff2026!'
    }, follow_redirects=True)
    assert login_res.status_code == 200
    assert b"National Homoeo Store &bull; Staff Panel" in login_res.data
    assert b"Test Patient" in login_res.data

if __name__ == '__main__':
    pytest.main(['-v'])

"""
Database helper module for National Homoeo Store, Raichur.
Handles SQLite connection, schema creation, and database queries.
"""

import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'clinic.db')


def get_db_connection():
    """
    Creates and returns a connection to the SQLite database.
    Uses sqlite3.Row so columns can be accessed by name (row['patient_name']).
    """
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    """
    Initializes the SQLite database tables for:
    1. appointments: Patient appointment requests
    2. medicines: Catalogue of approved homeopathic medicines
    3. medicine_enquiries: Patient inquiries about medicine availability
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Appointments Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            preferred_date TEXT NOT NULL,
            preferred_time TEXT NOT NULL,
            message TEXT,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 2. Medicines Table (Only factual, clinic-approved details; NO medical claims)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            potency_form TEXT,
            price TEXT,
            availability TEXT NOT NULL DEFAULT 'In Stock',
            description TEXT
        )
    """)

    # 3. Medicine Enquiries Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicine_enquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            visitor_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            medicine_name TEXT NOT NULL,
            message TEXT,
            status TEXT NOT NULL DEFAULT 'New',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

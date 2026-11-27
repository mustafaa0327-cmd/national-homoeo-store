# National Homoeo Store, Raichur — Official Website

A polished, mobile-friendly local website for **National Homoeo Store, Raichur**, built with **Python Flask, SQLite, HTML5, CSS3, and JavaScript**.

This website is designed specifically for a homoeopathic clinic and medicine store, allowing patients and visitors to:
- Learn about the clinic, consulting doctor, and homoeopathic services.
- Submit appointment requests with status tracking (Pending, Approved, Cancelled).
- Browse an authentic medicine catalogue with category filters and search.
- Send medicine stock availability enquiries directly to store staff.
- Access a private, password-protected staff portal to manage requests.
- Contact the clinic with a mobile-clickable phone link and location directions.

---

## 📁 Project Folder Structure

```
NHS/
│
├── app.py                     # Main Flask web application (routes, views, auth, validation)
├── database.py                # SQLite database connection & schema definitions
├── init_db.py                 # Script to create database tables and seed approved medicines
├── test_app.py                # Automated smoke tests to verify all routes & forms
├── requirements.txt           # Python dependencies (Flask, python-dotenv, Werkzeug)
├── .env.example               # Template for setting secure staff passwords & secret key
├── README.md                  # Beginner-friendly setup and operational instructions
│
├── static/
│   ├── css/
│   │   └── style.css          # Mobile-first stylesheet (healing green, gold, clean white)
│   ├── js/
│   │   └── main.js            # Frontend JavaScript (mobile menu, modals, date picker restrictions)
│   └── images/
│       ├── banner-placeholder.svg # High-resolution homoeopathy vector hero banner
│       └── README.txt         # Instructions for adding your custom clinic banner photo
│
└── templates/
    ├── base.html              # Core layout (header, nav bar, alert banners, footer, disclaimer)
    ├── index.html             # Homepage: Hero banner, Services, About clinic, Contact info
    ├── appointment.html       # Patient Appointment Request form with clear booking policies
    ├── medicines.html         # Medicine Catalogue with search, category filters & enquiry modal
    ├── staff_login.html       # Private login page for clinic staff
    └── staff_dashboard.html   # Staff management dashboard for appointments & stock enquiries
```

---

## 🚀 Beginner-Friendly Windows PowerShell Instructions

Follow these 5 simple steps in your Windows PowerShell terminal:

### Step 1: Open PowerShell in the Project Folder
Open PowerShell and navigate to the project directory:
```powershell
cd C:\Users\musta\OneDrive\Desktop\NHS
```
> **What this does:** Changes your active working folder in PowerShell to your NHS website directory.

---

### Step 2: Create and Activate a Python Virtual Environment
Run:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
> **What this does:**
> - `python -m venv venv` creates an isolated Python sandbox called `venv` so your website's packages don't interfere with other software on your PC.
> - `.\venv\Scripts\Activate.ps1` turns on this sandbox (you will see `(venv)` appear on the left of your terminal prompt).
> 
> *Note:* If PowerShell gives a script execution policy notice, you can run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and then run the activate command again.

---

### Step 3: Install Required Packages
Run:
```powershell
pip install -r requirements.txt
```
> **What this does:** Installs Flask, Werkzeug, and python-dotenv into your virtual environment.

---

### Step 4: Initialize the SQLite Database
Run:
```powershell
python init_db.py
```
> **What this does:** Creates the `clinic.db` SQLite database file and tables for appointment requests, medicine stock enquiries, and seeds 10 initial homoeopathic remedies with neutral clinical descriptions.

---

### Step 5: Start the Website Locally
Run:
```powershell
python app.py
```
> **What this does:** Starts the local development web server on your computer. You will see output showing that the server is running on `http://127.0.0.1:5000`.

---

### Step 6: Open the Website in Your Browser
Open Google Chrome, Microsoft Edge, or any browser and visit:
👉 **http://127.0.0.1:5000**

To stop the website at any time, click into the PowerShell window and press **Ctrl + C**.

---

## 🖼️ How to Add Your Clinic Banner Image

1. Place your clinic banner photo into the folder:
   `static/images/`
2. Name it **`banner.jpg`**, **`banner.png`**, or **`clinic-banner.jpg`**.
3. Refresh the website in your browser! The website will automatically detect your photo and replace the vector placeholder.

---

## 🔐 Staff Portal Login & Security Settings

### Accessing the Staff Portal
1. Navigate to: **http://127.0.0.1:5000/staff/login** (or click "Staff Login" in the top navigation).
2. Default login credentials:
   - **Username:** `staff`
   - **Password:** `clinicStaff2026!`

### Changing the Staff Password Safely
You do not need to edit any Python code to change the password:
1. Make a copy of `.env.example` and name it `.env`.
2. Open `.env` in Notepad and set your own secure password:
   ```env
   STAFF_USERNAME=staff
   STAFF_PASSWORD=YourOwnSecretPassword999!
   SECRET_KEY=generate_a_random_secret_string_here
   ```
3. Save the file and restart `python app.py`.

---

## 🩺 Clinical Neutrality & Patient Privacy

- **No Medical Claims:** The medicine catalogue displays only standardized remedy names, forms, and stock status. No cure claims or self-treatment dosages are present.
- **Appointment Request Clarity:** Patients are clearly informed upon submission that their request is *pending approval* and will be confirmed by phone call.
- **Data Privacy:** Patient phone numbers and appointment notes are kept strictly inside the local SQLite database and accessible only to authenticated staff through the private dashboard. No data is sent to external servers.

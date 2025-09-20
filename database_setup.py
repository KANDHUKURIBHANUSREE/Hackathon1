# database_setup.py (updated)
import sqlite3
import hashlib

def create_database():
    # Connect to SQLite database (or create if it doesn't exist)
    conn = sqlite3.connect('healthcare.db')
    cursor = conn.cursor()
    
    # Drop existing tables to recreate them with the correct schema
    cursor.execute("DROP TABLE IF EXISTS appointments")
    cursor.execute("DROP TABLE IF EXISTS patients")
    cursor.execute("DROP TABLE IF EXISTS doctors")
    cursor.execute("DROP TABLE IF EXISTS nurses")
    cursor.execute("DROP TABLE IF EXISTS users")
    
    # Create users table
    cursor.execute('''
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        full_name TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Create patients table
    cursor.execute('''
    CREATE TABLE patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        age INTEGER,
        gender TEXT,
        blood_type TEXT,
        medical_condition TEXT,
        insurance_provider TEXT,
        room_number TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''')
    
    # Create doctors table
    cursor.execute('''
    CREATE TABLE doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        specialty TEXT NOT NULL,
        license_number TEXT UNIQUE NOT NULL,
        hospital TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''')
    
    # Create nurses table
    cursor.execute('''
    CREATE TABLE nurses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        license_number TEXT UNIQUE NOT NULL,
        department TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''')
    
    # Create appointments table
    cursor.execute('''
    CREATE TABLE appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER NOT NULL,
        doctor_id INTEGER NOT NULL,
        appointment_date TIMESTAMP NOT NULL,
        discharge_date TIMESTAMP,
        admission_type TEXT,
        billing_amount REAL,
        medication TEXT,
        test_results TEXT,
        status TEXT DEFAULT 'Scheduled',
        notes TEXT,
        FOREIGN KEY (patient_id) REFERENCES patients(id),
        FOREIGN KEY (doctor_id) REFERENCES doctors(id)
    )
    ''')
    
    # Hash the passwords
    admin_password = hashlib.sha256("admin123".encode()).hexdigest()
    doctor_password = hashlib.sha256("doctor123".encode()).hexdigest()
    nurse_password = hashlib.sha256("nurse123".encode()).hexdigest()
    patient_password = hashlib.sha256("patient123".encode()).hexdigest()
    
    # Insert default admin
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role, email, full_name) VALUES (?, ?, ?, ?, ?)",
                  ("admin", admin_password, "admin", "admin@healthhub.com", "System Administrator"))
    
    # Insert default doctor
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role, email, full_name) VALUES (?, ?, ?, ?, ?)",
                  ("doctor", doctor_password, "doctor", "doctor@healthhub.com", "Dr. Kumar"))
    
    # Insert default nurse
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role, email, full_name) VALUES (?, ?, ?, ?, ?)",
                  ("nurse", nurse_password, "nurse", "nurse@healthhub.com", "Nurse Smith"))
    
    # Insert default patient
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role, email, full_name) VALUES (?, ?, ?, ?, ?)",
                  ("patient", patient_password, "patient", "patient@healthhub.com", "Priya Reddy"))
    
    # Add doctor details
    cursor.execute("INSERT OR IGNORE INTO doctors (user_id, specialty, license_number, hospital) VALUES (?, ?, ?, ?)",
                  (2, "Cardiology", "DOC12345", "Sons and Miller"))
    
    # Add nurse details
    cursor.execute("INSERT OR IGNORE INTO nurses (user_id, license_number, department) VALUES (?, ?, ?)",
                  (3, "NUR12345", "General"))
    
    # Add patient details
    cursor.execute("INSERT OR IGNORE INTO patients (user_id, age, gender, blood_type, medical_condition, insurance_provider, room_number) VALUES (?, ?, ?, ?, ?, ?, ?)",
                  (4, 30, "Female", "O+", "Diabetes", "ABC Health", "101"))
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    print("Database setup completed successfully!")

if __name__ == "__main__":
    create_database()
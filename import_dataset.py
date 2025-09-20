# import_dataset.py (updated)
import sqlite3
import pandas as pd
import hashlib
import random
import string
from datetime import datetime

def get_connection():
    return sqlite3.connect('healthcare.db')

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def generate_password(length=8):
    letters = string.ascii_letters + string.digits
    return ''.join(random.choice(letters) for i in range(length))

def import_dataset():
    # Connect to the database
    conn = get_connection()
    cursor = conn.cursor()
    
    # Drop existing tables to recreate them with the correct schema
    cursor.execute("DROP TABLE IF EXISTS appointments")
    cursor.execute("DROP TABLE IF EXISTS patients")
    cursor.execute("DROP TABLE IF EXISTS doctors")
    cursor.execute("DROP TABLE IF EXISTS nurses")
    cursor.execute("DROP TABLE IF EXISTS users")
    
    # Create tables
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
    
    cursor.execute('''
    CREATE TABLE nurses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        license_number TEXT UNIQUE NOT NULL,
        department TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''')
    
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
    
    # Read the dataset
    # Since we don't have the actual CSV file, we'll create a DataFrame from the provided data
    data = {
        'Name': ['Bobby JacksOn', 'LesLie TErRy', 'DaNnY sMitH', 'andrEw waTtS', 'adrIENNE bEll'],
        'Age': [30, 62, 76, 28, 43],
        'Gender': ['Male', 'Male', 'Female', 'Female', 'Female'],
        'Blood Type': ['B-', 'A+', 'A-', 'O+', 'AB+'],
        'Medical Condition': ['Cancer', 'Obesity', 'Obesity', 'Diabetes', 'Cancer'],
        'Date of Admission': ['2024-01-31', '2019-08-20', '2022-09-22', '2020-11-18', '2022-09-19'],
        'Doctor': ['Matthew Smith', 'Samantha Davies', 'Tiffany Mitchell', 'Kevin Wells', 'Kathleen Hanna'],
        'Hospital': ['Sons and Miller', 'Kim Inc', 'Cook PLC', 'Hernandez Rogers and Vang,', 'White-White'],
        'Insurance Provider': ['Blue Cross', 'Medicare', 'Aetna', 'Medicare', 'Aetna'],
        'Billing Amount': [18856.28, 33643.33, 27955.10, 37909.78, 14238.32],
        'Room Number': ['328', '265', '205', '450', '458'],
        'Admission Type': ['Urgent', 'Emergency', 'Emergency', 'Elective', 'Urgent'],
        'Discharge Date': ['2024-02-02', '2019-08-26', '2022-10-07', '2020-12-18', '2022-10-09'],
        'Medication': ['Paracetamol', 'Ibuprofen', 'Aspirin', 'Ibuprofen', 'Penicillin'],
        'Test Results': ['Normal', 'Inconclusive', 'Normal', 'Abnormal', 'Abnormal']
    }
    
    df = pd.DataFrame(data)
    
    # Process each row in the dataset
    for index, row in df.iterrows():
        # Process patient
        patient_name = row['Name'].title()
        patient_username = patient_name.lower().replace(' ', '_')
        patient_email = f"{patient_username}@example.com"
        patient_password = generate_password()
        
        # Create patient user
        cursor.execute("""
        INSERT INTO users (username, password, role, email, full_name)
        VALUES (?, ?, ?, ?, ?)
        """, (patient_username, hash_password(patient_password), 'patient', patient_email, patient_name))
        patient_user_id = cursor.lastrowid
        
        # Create patient record
        cursor.execute("""
        INSERT INTO patients (user_id, age, gender, blood_type, medical_condition, insurance_provider, room_number)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            patient_user_id, 
            row['Age'], 
            row['Gender'], 
            row['Blood Type'], 
            row['Medical Condition'], 
            row['Insurance Provider'],
            row['Room Number']
        ))
        
        # Process doctor
        doctor_name = row['Doctor']
        doctor_username = doctor_name.lower().replace(' ', '_')
        doctor_email = f"{doctor_username}@example.com"
        doctor_password = generate_password()
        
        # Create doctor user
        cursor.execute("""
        INSERT INTO users (username, password, role, email, full_name)
        VALUES (?, ?, ?, ?, ?)
        """, (doctor_username, hash_password(doctor_password), 'doctor', doctor_email, doctor_name))
        doctor_user_id = cursor.lastrowid
        
        # Create doctor record
        specialty = "General Practitioner"  # Default specialty
        license_number = f"DOC{random.randint(10000, 99999)}"
        
        cursor.execute("""
        INSERT INTO doctors (user_id, specialty, license_number, hospital)
        VALUES (?, ?, ?, ?)
        """, (doctor_user_id, specialty, license_number, row['Hospital']))
        
        # Get patient and doctor IDs
        cursor.execute("SELECT id FROM patients WHERE user_id = ?", (patient_user_id,))
        patient_id = cursor.fetchone()[0]
        
        cursor.execute("SELECT id FROM doctors WHERE user_id = ?", (doctor_user_id,))
        doctor_id = cursor.fetchone()[0]
        
        # Create appointment
        appointment_date = datetime.strptime(row['Date of Admission'], '%Y-%m-%d')
        discharge_date = datetime.strptime(row['Discharge Date'], '%Y-%m-%d') if pd.notna(row['Discharge Date']) else None
        
        cursor.execute("""
        INSERT INTO appointments (patient_id, doctor_id, appointment_date, discharge_date, admission_type, billing_amount, medication, test_results)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            patient_id,
            doctor_id,
            appointment_date,
            discharge_date,
            row['Admission Type'],
            row['Billing Amount'],
            row['Medication'],
            row['Test Results']
        ))
    
    # Create default admin user
    admin_username = "admin"
    admin_password = "admin123"
    admin_email = "admin@healthhub.com"
    admin_full_name = "System Administrator"
    
    cursor.execute("""
    INSERT INTO users (username, password, role, email, full_name)
    VALUES (?, ?, ?, ?, ?)
    """, (admin_username, hash_password(admin_password), 'admin', admin_email, admin_full_name))
    
    # Create default nurse user
    nurse_username = "nurse"
    nurse_password = "nurse123"
    nurse_email = "nurse@healthhub.com"
    nurse_full_name = "Nurse Smith"
    
    cursor.execute("""
    INSERT INTO users (username, password, role, email, full_name)
    VALUES (?, ?, ?, ?, ?)
    """, (nurse_username, hash_password(nurse_password), 'nurse', nurse_email, nurse_full_name))
    
    nurse_user_id = cursor.lastrowid
    nurse_license_number = f"NUR{random.randint(10000, 99999)}"
    
    cursor.execute("""
    INSERT INTO nurses (user_id, license_number, department)
    VALUES (?, ?, ?)
    """, (nurse_user_id, nurse_license_number, "General"))
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    
    print("Dataset imported successfully!")
    print("Default login credentials:")
    print(f"Admin: username={admin_username}, password={admin_password}")
    print(f"Nurse: username={nurse_username}, password={nurse_password}")
    print(f"Patient: username={patient_username}, password={patient_password}")
    print(f"Doctor: username={doctor_username}, password={doctor_password}")

if __name__ == "__main__":
    import_dataset()
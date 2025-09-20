# nurse_dashboard.py (updated)
import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

def get_connection():
    return sqlite3.connect('healthcare.db')

def nurse_dashboard():
    st.title("Nurse Dashboard")
    st.write("Welcome to the Nurse Dashboard")
    
    # Get nurse details
    conn = get_connection()
    nurse_id = conn.execute("SELECT id FROM nurses WHERE user_id = ?", (st.session_state.user_id,)).fetchone()[0]
    nurse_name = conn.execute("SELECT full_name FROM users WHERE id = ?", (st.session_state.user_id,)).fetchone()[0]
    
    st.subheader(f"Nurse {nurse_name}")
    
    # Today's appointments
    today = datetime.now().strftime("%Y-%m-%d")
    today_appointments = pd.read_sql("""
    SELECT a.id, u.full_name AS patient, d.specialty, a.appointment_date, a.admission_type, a.medical_condition
    FROM appointments a
    JOIN patients p ON a.patient_id = p.id
    JOIN users u ON p.user_id = u.id
    JOIN doctors d ON a.doctor_id = d.id
    WHERE DATE(a.appointment_date) = ?
    ORDER BY a.appointment_date
    """, conn, params=(today,))
    
    st.subheader("Today's Appointments")
    if not today_appointments.empty:
        st.dataframe(today_appointments)
        
        # Select an appointment to update
        selected_appointment_id = st.selectbox("Select an appointment to update", today_appointments['id'])
        
        if st.button("Update Appointment Status"):
            st.session_state.selected_appointment_id = selected_appointment_id
            st.experimental_rerun()
    else:
        st.write("No appointments scheduled for today.")
    
    # Update appointment status if selected
    if 'selected_appointment_id' in st.session_state:
        st.subheader("Update Appointment Status")
        appointment_id = st.session_state.selected_appointment_id
        
        # Get current status
        current_status = conn.execute("SELECT status FROM appointments WHERE id = ?", (appointment_id,)).fetchone()[0]
        
        # New status options
        status_options = ["Scheduled", "In Progress", "Completed", "Cancelled", "No-show"]
        new_status = st.selectbox("New Status", status_options, index=status_options.index(current_status))
        
        if st.button("Update Status"):
            conn.execute("UPDATE appointments SET status = ? WHERE id = ?", (new_status, appointment_id))
            conn.commit()
            st.success("Appointment status updated successfully!")
            del st.session_state.selected_appointment_id
            st.experimental_rerun()
    
    # Patient lookup
    st.subheader("Patient Lookup")
    search_term = st.text_input("Search by patient name")
    
    if search_term:
        patients = pd.read_sql("""
        SELECT p.id, u.full_name, p.age, p.gender, p.medical_condition
        FROM patients p
        JOIN users u ON p.user_id = u.id
        WHERE u.full_name LIKE ?
        """, conn, params=(f"%{search_term}%",))
        
        if not patients.empty:
            st.dataframe(patients)
            
            # Select a patient to view details
            selected_patient_id = st.selectbox("Select a patient to view details", patients['id'])
            
            if st.button("View Patient Details"):
                st.session_state.selected_patient_id = selected_patient_id
                st.experimental_rerun()
        else:
            st.write("No patients found matching your search.")
    
    # View patient details if selected
    if 'selected_patient_id' in st.session_state:
        st.subheader("Patient Details")
        patient_id = st.session_state.selected_patient_id
        
        # Get patient information
        patient_info = pd.read_sql("""
        SELECT p.id, u.full_name, p.age, p.gender, p.blood_type, p.medical_condition, p.insurance_provider
        FROM patients p
        JOIN users u ON p.user_id = u.id
        WHERE p.id = ?
        """, conn, params=(patient_id,)).iloc[0]
        
        col1, col2 = st.columns(2)
        col1.write(f"**Name:** {patient_info['full_name']}")
        col1.write(f"**Age:** {patient_info['age']}")
        col1.write(f"**Gender:** {patient_info['gender']}")
        col2.write(f"**Blood Type:** {patient_info['blood_type']}")
        col2.write(f"**Medical Condition:** {patient_info['medical_condition']}")
        col2.write(f"**Insurance Provider:** {patient_info['insurance_provider']}")
        
        # Patient's appointments
        st.subheader("Patient's Appointments")
        patient_appointments = pd.read_sql("""
        SELECT a.id, u.full_name AS doctor, a.appointment_date, a.admission_type, a.medication, a.test_results
        FROM appointments a
        JOIN doctors d ON a.doctor_id = d.id
        JOIN users u ON d.user_id = u.id
        WHERE a.patient_id = ?
        ORDER BY a.appointment_date DESC
        """, conn, params=(patient_id,))
        
        if not patient_appointments.empty:
            st.dataframe(patient_appointments)
        else:
            st.write("No appointments found for this patient.")
    
    conn.close()
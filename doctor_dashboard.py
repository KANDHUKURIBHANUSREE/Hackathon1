# doctor_dashboard.py (updated)
import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, timedelta

def get_connection():
    return sqlite3.connect('healthcare.db')

def doctor_dashboard():
    st.title("Doctor Dashboard")
    st.write("Welcome to the Doctor Dashboard")
    
    # Get doctor details
    conn = get_connection()
    doctor_id = conn.execute("SELECT id FROM doctors WHERE user_id = ?", (st.session_state.user_id,)).fetchone()[0]
    doctor_name = conn.execute("SELECT full_name FROM users WHERE id = ?", (st.session_state.user_id,)).fetchone()[0]
    hospital = conn.execute("SELECT hospital FROM doctors WHERE id = ?", (doctor_id,)).fetchone()[0]
    
    st.subheader(f"Dr. {doctor_name}")
    st.write(f"Hospital: {hospital}")
    
    # Today's appointments
    today = datetime.now().strftime("%Y-%m-%d")
    today_appointments = pd.read_sql("""
    SELECT a.id, u.full_name AS patient, a.appointment_date, a.admission_type, a.medical_condition, a.test_results
    FROM appointments a
    JOIN patients p ON a.patient_id = p.id
    JOIN users u ON p.user_id = u.id
    WHERE a.doctor_id = ? AND DATE(a.appointment_date) = ?
    ORDER BY a.appointment_date
    """, conn, params=(doctor_id, today))
    
    st.subheader("Today's Appointments")
    if not today_appointments.empty:
        st.dataframe(today_appointments)
        
        # Select an appointment to view details
        selected_appointment_id = st.selectbox("Select an appointment to view details", today_appointments['id'])
        
        if st.button("View Appointment Details"):
            st.session_state.selected_appointment_id = selected_appointment_id
            st.experimental_rerun()
    else:
        st.write("No appointments scheduled for today.")
    
    # View appointment details if selected
    if 'selected_appointment_id' in st.session_state:
        st.subheader("Appointment Details")
        appointment_id = st.session_state.selected_appointment_id
        
        # Get appointment details
        appointment_details = pd.read_sql("""
        SELECT 
            a.id, 
            u.full_name AS patient, 
            a.appointment_date, 
            a.discharge_date, 
            a.admission_type, 
            a.billing_amount, 
            a.medication, 
            a.test_results,
            p.age,
            p.gender,
            p.blood_type,
            p.medical_condition,
            p.insurance_provider
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        JOIN users u ON p.user_id = u.id
        WHERE a.id = ?
        """, conn, params=(appointment_id,)).iloc[0]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**Patient:** {appointment_details['patient']}")
            st.write(f"**Age:** {appointment_details['age']}")
            st.write(f"**Gender:** {appointment_details['gender']}")
            st.write(f"**Blood Type:** {appointment_details['blood_type']}")
            st.write(f"**Medical Condition:** {appointment_details['medical_condition']}")
            st.write(f"**Insurance Provider:** {appointment_details['insurance_provider']}")
        
        with col2:
            st.write(f"**Appointment Date:** {appointment_details['appointment_date']}")
            st.write(f"**Discharge Date:** {appointment_details['discharge_date']}")
            st.write(f"**Admission Type:** {appointment_details['admission_type']}")
            st.write(f"**Billing Amount:** ${appointment_details['billing_amount']:.2f}")
            st.write(f"**Medication:** {appointment_details['medication']}")
            st.write(f"**Test Results:** {appointment_details['test_results']}")
        
        # Update appointment
        st.subheader("Update Appointment")
        with st.form("update_appointment"):
            medication = st.text_input("Medication", value=appointment_details['medication'])
            test_results = st.selectbox("Test Results", ["Normal", "Abnormal", "Inconclusive"], 
                                      index=["Normal", "Abnormal", "Inconclusive"].index(appointment_details['test_results']) if appointment_details['test_results'] in ["Normal", "Abnormal", "Inconclusive"] else 0)
            notes = st.text_area("Notes")
            
            submitted = st.form_submit_button("Update Appointment")
            
            if submitted:
                conn.execute("""
                UPDATE appointments 
                SET medication = ?, test_results = ?, notes = ?
                WHERE id = ?
                """, (medication, test_results, notes, appointment_id))
                conn.commit()
                st.success("Appointment updated successfully!")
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
        SELECT p.id, u.full_name, u.email, p.age, p.gender, p.blood_type, p.medical_condition, p.insurance_provider
        FROM patients p
        JOIN users u ON p.user_id = u.id
        WHERE p.id = ?
        """, conn, params=(patient_id,)).iloc[0]
        
        col1, col2 = st.columns(2)
        col1.write(f"**Name:** {patient_info['full_name']}")
        col1.write(f"**Age:** {patient_info['age']}")
        col1.write(f"**Gender:** {patient_info['gender']}")
        col2.write(f"**Email:** {patient_info['email']}")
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
# patient_dashboard.py (updated)
import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, timedelta

def get_connection():
    return sqlite3.connect('healthcare.db')

def patient_dashboard():
    st.title("Patient Dashboard")
    st.write("Welcome to the Patient Dashboard")
    
    # Get patient details
    conn = get_connection()
    patient_id = conn.execute("SELECT id FROM patients WHERE user_id = ?", (st.session_state.user_id,)).fetchone()[0]
    patient_name = conn.execute("SELECT full_name FROM users WHERE id = ?", (st.session_state.user_id,)).fetchone()[0]
    
    st.subheader(f"Welcome, {patient_name}")
    
    # Patient information
    patient_info = pd.read_sql("""
    SELECT p.age, p.gender, p.blood_type, p.medical_condition, p.insurance_provider
    FROM patients p
    WHERE p.user_id = ?
    """, conn, params=(st.session_state.user_id,)).iloc[0]
    
    st.subheader("Your Information")
    col1, col2 = st.columns(2)
    col1.write(f"**Age:** {patient_info['age']}")
    col1.write(f"**Gender:** {patient_info['gender']}")
    col1.write(f"**Blood Type:** {patient_info['blood_type']}")
    col2.write(f"**Medical Condition:** {patient_info['medical_condition']}")
    col2.write(f"**Insurance Provider:** {patient_info['insurance_provider']}")
    
    # Appointments
    st.subheader("Your Appointments")
    appointments = pd.read_sql("""
    SELECT a.id, u.full_name AS doctor, d.hospital, a.appointment_date, a.discharge_date, a.admission_type, a.medication, a.test_results
    FROM appointments a
    JOIN doctors d ON a.doctor_id = d.id
    JOIN users u ON d.user_id = u.id
    WHERE a.patient_id = ?
    ORDER BY a.appointment_date DESC
    """, conn, params=(patient_id,))
    
    if not appointments.empty:
        st.dataframe(appointments)
        
        # View appointment details
        selected_appointment_id = st.selectbox("Select an appointment to view details", appointments['id'])
        
        if st.button("View Appointment Details"):
            st.session_state.selected_appointment_id = selected_appointment_id
            st.experimental_rerun()
    else:
        st.write("No appointments found.")
    
    # View appointment details if selected
    if 'selected_appointment_id' in st.session_state:
        st.subheader("Appointment Details")
        appointment_id = st.session_state.selected_appointment_id
        
        # Get appointment details
        appointment_details = pd.read_sql("""
        SELECT 
            a.id, 
            u.full_name AS doctor, 
            d.hospital,
            a.appointment_date, 
            a.discharge_date, 
            a.admission_type, 
            a.billing_amount, 
            a.medication, 
            a.test_results
        FROM appointments a
        JOIN doctors d ON a.doctor_id = d.id
        JOIN users u ON d.user_id = u.id
        WHERE a.id = ?
        """, conn, params=(appointment_id,)).iloc[0]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**Doctor:** {appointment_details['doctor']}")
            st.write(f"**Hospital:** {appointment_details['hospital']}")
            st.write(f"**Appointment Date:** {appointment_details['appointment_date']}")
            st.write(f"**Discharge Date:** {appointment_details['discharge_date']}")
        
        with col2:
            st.write(f"**Admission Type:** {appointment_details['admission_type']}")
            st.write(f"**Billing Amount:** ${appointment_details['billing_amount']:.2f}")
            st.write(f"**Medication:** {appointment_details['medication']}")
            st.write(f"**Test Results:** {appointment_details['test_results']}")
    
    conn.close()
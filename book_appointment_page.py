# book_appointment_page.py (updated)
import streamlit as st
from datetime import datetime, timedelta

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def book_appointment_page():
    st.title("Book Appointment")
    st.write("Schedule an appointment with one of our healthcare providers.")
    
    # Only allow booking if logged in
    if not st.session_state.logged_in:
        st.warning("Please log in to book an appointment.")
        if st.button("Login", key="appointment_login"):
            set_page("login")
        return
    
    # Appointment booking form
    with st.form("appointment_form"):
        st.subheader("Appointment Details")
        
        col1, col2 = st.columns(2)
        with col1:
            specialty = st.selectbox("Specialty", ["Cardiology", "Dermatology", "Pediatrics", "Orthopedics", "General Practice"])
        with col2:
            doctor = st.selectbox("Doctor", ["Dr. Kumar", "Dr. Smith", "Dr. Johnson", "Dr. Williams"])
        
        col1, col2 = st.columns(2)
        with col1:
            date = st.date_input("Date", min_value=datetime.now().date(), max_value=datetime.now().date() + timedelta(days=30))
        with col2:
            time = st.time_input("Time")
        
        reason = st.text_area("Reason for Appointment")
        
        submitted = st.form_submit_button("Book Appointment")
        
        if submitted:
            st.success("Appointment booked successfully! You will receive a confirmation shortly.")
    
    # Fixed back button to redirect to home page
    if st.button("← Back to Home", key="appointment_back"):
        set_page("home")
# app.py (updated for full-screen layout)
import streamlit as st
import sqlite3
import hashlib
from datetime import datetime

# Import page functions
from home import home_page, set_page
from login_page import login_page
from register_page import register_page
from features_page import features_page
from for_doctors_page import for_doctors_page
from contact_page import contact_page
from book_appointment_page import book_appointment_page
from find_doctor_page import find_doctor_page
from patient_portal_page import patient_portal_page
from admin_dashboard import admin_dashboard
from doctor_dashboard import doctor_dashboard
from nurse_dashboard import nurse_dashboard
from patient_dashboard import patient_dashboard

# Import dataset import function
from import_dataset import import_dataset

# Database connection
def get_connection():
    return sqlite3.connect('healthcare.db')

# Password hashing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Check login credentials
def check_login(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    hashed_password = hash_password(password)
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, hashed_password))
    user = cursor.fetchone()
    conn.close()
    return user

# Get user details
def get_user_details(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.role = None
    st.session_state.page = "home"  # Default to home page

# Configure the page layout
st.set_page_config(
    page_title="HealthHub - Healthcare Management System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Main application
def main():
    # Check if page parameter is in URL
    query_params = st.query_params
    if 'page' in query_params:
        st.session_state.page = query_params['page']
    
    if st.session_state.logged_in:
        # Display user info and logout button
        user = get_user_details(st.session_state.user_id)
        st.sidebar.write(f"Logged in as: {user[5]} ({user[3]})")
        if st.sidebar.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.role = None
            st.session_state.page = "home"
            st.success("You have been logged out successfully!")
            st.rerun()
        
        # Route to appropriate dashboard based on role
        if st.session_state.role == 'admin':
            admin_dashboard()
        elif st.session_state.role == 'doctor':
            doctor_dashboard()
        elif st.session_state.role == 'nurse':
            nurse_dashboard()
        elif st.session_state.role == 'patient':
            patient_dashboard()
    else:
        # Route to appropriate page based on session state
        if st.session_state.page == "home":
            home_page()
        elif st.session_state.page == "login":
            login_page()
        elif st.session_state.page == "register":
            register_page()
        elif st.session_state.page == "features":
            features_page()
        elif st.session_state.page == "for_doctors":
            for_doctors_page()
        elif st.session_state.page == "contact":
            contact_page()
        elif st.session_state.page == "book_appointment":
            book_appointment_page()
        elif st.session_state.page == "find_doctor":
            find_doctor_page()
        elif st.session_state.page == "patient_portal":
            patient_portal_page()
        else:
            home_page()  # Default to home page

if __name__ == "__main__":
    main()
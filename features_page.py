# features_page.py (updated)
import streamlit as st

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def features_page():
    st.title("Features")
    st.write("This page will showcase all the features of HealthHub.")
    
    st.subheader("Appointment Booking")
    st.write("Easily book appointments with your preferred doctors and specialists.")
    
    st.subheader("Electronic Health Records")
    st.write("Securely access your medical history, test results, and prescriptions.")
    
    st.subheader("Telemedicine")
    st.write("Connect with your healthcare provider through video calls from the comfort of your home.")
    
    st.subheader("Prescription Management")
    st.write("Request refills and manage your medications online.")
    
    st.subheader("Health Tracking")
    st.write("Monitor your health metrics and track your progress over time.")
    
    # Fixed back button to redirect to home page
    if st.button("← Back to Home", key="features_back"):
        set_page("home")
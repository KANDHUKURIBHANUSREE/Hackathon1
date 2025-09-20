# patient_portal_page.py (updated)
import streamlit as st

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def patient_portal_page():
    st.title("Patient Portal")
    st.write("Access your health information and manage your care.")
    
    # Only allow access if logged in
    if not st.session_state.logged_in:
        st.warning("Please log in to access the Patient Portal.")
        if st.button("Login", key="portal_login"):
            set_page("login")
        return
    
    st.subheader("Welcome to Your Patient Portal")
    
    # Portal options
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Appointments")
        st.write("View upcoming appointments and schedule new ones.")
        if st.button("View Appointments", key="view_appointments"):
            st.session_state.page = "appointments"
            st.experimental_rerun()
        
        st.write("### Medical Records")
        st.write("Access your medical history, test results, and more.")
        if st.button("View Medical Records", key="view_records"):
            st.session_state.page = "medical_records"
            st.experimental_rerun()
    
    with col2:
        st.write("### Prescriptions")
        st.write("Manage your medications and request refills.")
        if st.button("View Prescriptions", key="view_prescriptions"):
            st.session_state.page = "prescriptions"
            st.experimental_rerun()
        
        st.write("### Billing")
        st.write("View and pay your medical bills online.")
        if st.button("View Billing", key="view_billing"):
            st.session_state.page = "billing"
            st.experimental_rerun()
    
    # Fixed back button to redirect to home page
    if st.button("← Back to Home", key="portal_back"):
        set_page("home")
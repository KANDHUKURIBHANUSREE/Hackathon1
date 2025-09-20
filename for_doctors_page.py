# for_doctors_page.py (updated)
import streamlit as st

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def for_doctors_page():
    st.title("For Doctors")
    st.write("Join HealthHub and transform your practice.")
    
    st.subheader("Why Choose HealthHub?")
    st.write("HealthHub provides healthcare professionals with the tools they need to deliver exceptional care.")
    
    st.subheader("Streamlined Workflow")
    st.write("Manage appointments, access patient records, and prescribe medications all in one place.")
    
    st.subheader("Telemedicine Capabilities")
    st.write("Conduct virtual visits and expand your reach to patients who cannot visit in person.")
    
    st.subheader("Analytics and Insights")
    st.write("Gain valuable insights into your practice with our comprehensive analytics tools.")
    
    st.subheader("Join Our Network")
    st.write("Become part of a growing network of healthcare professionals dedicated to improving patient care.")
    
    # Fixed back button to redirect to home page
    if st.button("← Back to Home", key="doctors_back"):
        set_page("home")
    
    # Fixed register button to redirect to register page
    if st.button("Register as a Doctor", key="register_doctor"):
        set_page("register")
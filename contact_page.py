# contact_page.py (updated)
import streamlit as st

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def contact_page():
    st.title("Contact Us")
    st.write("We'd love to hear from you!")
    
    st.subheader("Get in Touch")
    st.write("If you have any questions or feedback, please don't hesitate to reach out.")
    
    with st.form("contact_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        subject = st.selectbox("Subject", ["General Inquiry", "Technical Support", "Billing Question", "Feedback"])
        message = st.text_area("Message")
        
        submitted = st.form_submit_button("Send Message")
        
        if submitted:
            st.success("Thank you for your message! We'll get back to you soon.")
    
    st.subheader("Contact Information")
    st.write("**Email:** info@healthhub.com")
    st.write("**Phone:** +1 (555) 123-4567")
    st.write("**Address:** 123 Healthcare Ave, Medical City, MC 12345")
    
    # Fixed back button to redirect to home page
    if st.button("← Back to Home", key="contact_back"):
        set_page("home")
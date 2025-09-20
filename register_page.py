# register_page.py (updated)
import streamlit as st
import hashlib

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def register_page():
    # Custom CSS for styling
    st.markdown("""
    <style>
        .register-container {
            max-width: 600px;
            margin: 0 auto;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            background-color: #f8fafc;
        }
        .register-header {
            text-align: center;
            margin-bottom: 30px;
        }
        .register-form {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        .register-button {
            background-color: #0d9488;
            color: white;
            border: none;
            padding: 12px;
            border-radius: 5px;
            cursor: pointer;
            font-weight: bold;
        }
        .register-button:hover {
            background-color: #0f766e;
        }
        .back-button {
            background-color: transparent;
            border: none;
            color: #0d9488;
            cursor: pointer;
            margin-bottom: 20px;
            font-size: 16px;
            display: flex;
            align-items: center;
            gap: 5px;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Back button - Fixed to redirect to home page
    if st.button("← Back", key="register_back"):
        set_page("home")
    
    # Registration container
    st.markdown("""
    <div class="register-container">
        <div class="register-header">
            <h1>✨ Create Account</h1>
            <p>Join HealthHub today</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("register_form"):
        # Role selection using selectbox
        role = st.selectbox(
            "Select your role:",
            ["Patient", "Doctor", "Nurse"],
            index=0
        )
        
        # Personal information
        full_name = st.text_input("Full Name")
        
        col1, col2 = st.columns(2)
        with col1:
            dob = st.date_input("Date of Birth")
        with col2:
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        
        # Contact information
        email = st.text_input("Email")
        phone = st.text_input("Phone Number")
        
        # Password - Removed confirm password field
        password = st.text_input("Password", type="password")
        
        # Terms and conditions
        agree_terms = st.checkbox("I agree to the Terms & Conditions and HIPAA Notice")
        
        # Submit button
        register_button = st.form_submit_button("CREATE ACCOUNT")
    
    # Login link - Fixed to redirect to login page
    if st.button("Already have an account? Login", key="login_link"):
        set_page("login")
    
    # Handle registration form submission
    if register_button:
        if not all([full_name, email, phone, password]):
            st.error("Please fill in all required fields")
        elif not agree_terms:
            st.error("You must agree to the Terms & Conditions and HIPAA Notice")
        else:
            # Here you would typically save the user to the database
            # For now, we'll just show a success message
            st.success(f"Account created successfully! Welcome to HealthHub, {full_name}!")
            set_page("login")
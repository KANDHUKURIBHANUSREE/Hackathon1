# login_page.py (updated)
import streamlit as st
import hashlib

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def login_page():
    # Custom CSS for styling
    st.markdown("""
    <style>
        .login-container {
            max-width: 500px;
            margin: 0 auto;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            background-color: #f8fafc;
        }
        .login-header {
            text-align: center;
            margin-bottom: 30px;
        }
        .login-form {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        .login-button {
            background-color: #0d9488;
            color: white;
            border: none;
            padding: 12px;
            border-radius: 5px;
            cursor: pointer;
            font-weight: bold;
        }
        .login-button:hover {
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
    if st.button("← Back", key="login_back"):
        set_page("home")
    
    # Login container
    st.markdown("""
    <div class="login-container">
        <div class="login-header">
            <h1>🔐 Login</h1>
            <p>Welcome back to HealthHub</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("login_form"):
        username = st.text_input("Username or Email")
        password = st.text_input("Password", type="password")
        remember_me = st.checkbox("Remember me")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            login_as_patient = st.form_submit_button("Login as Patient")
        with col2:
            login_as_doctor = st.form_submit_button("Login as Doctor")
        with col3:
            login_as_nurse = st.form_submit_button("Login as Nurse")
        with col4:
            login_as_admin = st.form_submit_button("Login as Admin")
        
        forgot_password = st.markdown("[Forgot Password?](#)")
    
    # Sign up link - Fixed to redirect to register page
    if st.button("Don't have an account? Sign Up", key="signup_link"):
        set_page("register")
    
    # Handle login form submission
    if login_as_patient or login_as_doctor or login_as_nurse or login_as_admin:
        # Determine role based on button clicked
        if login_as_patient:
            role = "patient"
        elif login_as_doctor:
            role = "doctor"
        elif login_as_nurse:
            role = "nurse"
        else:
            role = "admin"
        
        # Here you would typically check credentials against the database
        # For now, we'll just simulate a successful login
        if username and password:
            st.session_state.logged_in = True
            st.session_state.user_id = 1  # Placeholder
            st.session_state.role = role
            st.success(f"Successfully logged in as {role}!")
            st.rerun()
        else:
            st.error("Please enter both username and password")
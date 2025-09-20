# home.py (with layout modifications)
import streamlit as st
import streamlit.components.v1 as components

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def home_page():
    # Hide Streamlit's default elements
    hide_streamlit_style = """
    <style>
        /* Hide the top header */
        .stApp header {
            display: none;
        }
        
        /* Hide the sidebar */
        .stApp [data-testid="stSidebar"] {
            display: none;
        }
        
        /* Remove padding and margins */
        .stApp {
            margin-top: 0;
            padding-top: 0;
        }
        
        .block-container {
            padding-top: 0;
            padding-bottom: 0;
            margin-top: 0;
            margin-bottom: 0;
            max-width: 100%;
        }
        
        /* Full screen layout */
        .main-container {
            width: 100%;
            max-width: 100%;
            padding: 0;
            margin: 0;
            overflow-x: hidden;
        }
        
        /* Global styles */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background-color: #f8fafc;
            color: #334155;
            line-height: 1.6;
            overflow-x: hidden;
        }
        
        /* Add space at the top */
        .top-spacer {
            height: 20px;
            width: 100%;
        }
        
        /* Navigation bar - updated to not be fixed at top */
        .navbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px 50px;
            background-color: #ffffff;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
            width: 100%;
            margin-top: 20px; /* Added margin to move it down from the top */
        }
        
        .logo {
            display: flex;
            align-items: center;
            font-size: 28px;
            font-weight: 700;
            color: #0d9488;
        }
        
        .logo-icon {
            margin-right: 10px;
            font-size: 32px;
        }
        
        .nav-links {
            display: flex;
            list-style: none;
        }
        
        .nav-links li {
            margin-left: 30px;
        }
        
        .nav-links a {
            text-decoration: none;
            color: #334155;
            font-weight: 500;
            font-size: 16px;
            transition: color 0.3s;
        }
        
        .nav-links a:hover {
            color: #0d9488;
        }
        
        .auth-buttons {
            display: flex;
            gap: 15px;
        }
        
        .btn {
            padding: 10px 20px;
            border-radius: 6px;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.3s;
            border: none;
            font-size: 16px;
            text-decoration: none;
            display: inline-block;
        }
        
        .btn-outline {
            background-color: transparent;
            color: #0d9488;
            border: 1px solid #0d9488;
        }
        
        .btn-outline:hover {
            background-color: #0d9488;
            color: white;
        }
        
        .btn-primary {
            background-color: #0d9488;
            color: white;
        }
        
        .btn-primary:hover {
            background-color: #0f766e;
        }
        
        /* Hero section - updated to have text on left and image on right */
        .hero {
            margin-top: 20px; /* Reduced margin since header is not fixed */
            padding: 100px 50px;
            background: linear-gradient(135deg, #f0fdfa 0%, #ccfbf1 100%);
            display: flex;
            align-items: center;
            min-height: 80vh;
        }
        
        .hero-content {
            width: 50%;
            text-align: left;
            padding-right: 40px;
        }
        
        .hero-title {
            font-size: 36px; /* Decreased from 48px */
            font-weight: 700;
            color: #0c4a6e;
            line-height: 1.2;
            margin-bottom: 20px;
        }
        
        .hero-subtitle {
            font-size: 20px;
            color: #334155;
            margin-bottom: 30px;
            line-height: 1.6;
        }
        
        .hero-buttons {
            display: flex;
            gap: 20px;
            margin-top: 30px;
        }
        
        .hero-image {
            width: 50%;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        }
        
        /* Features section */
        .features {
            padding: 100px 50px;
            text-align: center;
            width: 100%;
        }
        
        .section-title {
            font-size: 36px;
            font-weight: 700;
            color: #0c4a6e;
            margin-bottom: 20px;
            text-align: center; /* Ensure centered */
        }
        
        .section-subtitle {
            font-size: 18px;
            color: #64748b;
            max-width: 700px;
            margin: 0 auto 60px;
            text-align: center; /* Ensure centered */
        }
        
        .features-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 30px;
        }
        
        .feature-card {
            background-color: white;
            padding: 40px 30px;
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.05);
            transition: transform 0.3s, box-shadow 0.3s;
        }
        
        .feature-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.1);
        }
        
        .feature-icon {
            font-size: 48px;
            margin-bottom: 20px;
            color: #0d9488;
        }
        
        .feature-title {
            font-size: 22px;
            font-weight: 600;
            color: #0c4a6e;
            margin-bottom: 15px;
        }
        
        .feature-description {
            color: #64748b;
            line-height: 1.6;
        }
        
        /* About section */
        .about {
            padding: 100px 50px;
            background-color: #f8fafc;
            width: 100%;
        }
        
        .about-content {
            display: flex;
            align-items: center;
            gap: 50px;
        }
        
        .about-text {
            flex: 1;
        }
        
        .about-title {
            font-size: 36px;
            font-weight: 700;
            color: #0c4a6e;
            margin-bottom: 30px;
        }
        
        .about-paragraph {
            font-size: 18px;
            color: #334155;
            margin-bottom: 20px;
            line-height: 1.7;
        }
        
        .about-image {
            flex: 1;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        }
        
        /* Stats section */
        .stats {
            padding: 80px 50px;
            background-color: #0d9488;
            color: white;
            width: 100%;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 30px;
            text-align: center;
        }
        
        .stat-item {
            padding: 20px;
        }
        
        .stat-number {
            font-size: 48px;
            font-weight: 700;
            margin-bottom: 10px;
        }
        
        .stat-label {
            font-size: 18px;
            opacity: 0.9;
        }
        
        /* Testimonials section */
        .testimonials {
            padding: 100px 50px;
            text-align: center;
            width: 100%;
        }
        
        .testimonials-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-top: 50px;
        }
        
        .testimonial-card {
            background-color: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.05);
            text-align: left;
        }
        
        .testimonial-text {
            font-size: 16px;
            color: #334155;
            line-height: 1.6;
            margin-bottom: 20px;
            font-style: italic;
        }
        
        .testimonial-author {
            display: flex;
            align-items: center;
        }
        
        .author-avatar {
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background-color: #e2e8f0;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 15px;
            font-weight: 700;
            color: #0d9488;
        }
        
        .author-info {
            flex: 1;
        }
        
        .author-name {
            font-weight: 600;
            color: #0c4a6e;
        }
        
        .author-title {
            font-size: 14px;
            color: #64748b;
        }
        
        /* CTA section - updated to center text and button */
        .cta {
            padding: 100px 50px;
            background: linear-gradient(135deg, #0d9488 0%, #0f766e 100%);
            text-align: center;
            color: white;
            width: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }
        
        .cta-content {
            max-width: 800px;
            margin: 0 auto;
        }
        
        .cta-title {
            font-size: 36px;
            font-weight: 700;
            margin-bottom: 20px;
        }
        
        .cta-subtitle {
            font-size: 18px;
            margin: 0 auto 30px;
            opacity: 0.9;
            text-align: center; /* Ensure subtitle is centered */
            max-width: 700px; /* Added max-width for better readability */
        }
        
        /* Centered CTA button container */
        .cta-button-container {
            display: flex;
            justify-content: center;
            margin-top: 30px;
            width: 100%;
        }
        
        /* Custom CTA button styling */
        .custom-cta-button {
            background-color: white;
            color: #0d9488;
            padding: 15px 30px;
            border-radius: 6px;
            font-weight: 600;
            font-size: 18px;
            cursor: pointer;
            transition: transform 0.3s, box-shadow 0.3s;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            border: none;
            text-align: center;
        }
        
        .custom-cta-button:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 15px rgba(0,0,0,0.2);
        }
        
        /* Footer */
        .footer {
            background-color: #0c4a6e;
            color: white;
            padding: 80px 50px 40px;
            width: 100%;
        }
        
        .footer-content {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 40px;
            margin-bottom: 60px;
        }
        
        .footer-column h3 {
            font-size: 20px;
            margin-bottom: 25px;
            color: #f0fdfa;
        }
        
        .footer-links {
            list-style: none;
        }
        
        .footer-links li {
            margin-bottom: 15px;
        }
        
        .footer-links a {
            color: #cbd5e1;
            text-decoration: none;
            transition: color 0.3s;
        }
        
        .footer-links a:hover {
            color: #f0fdfa;
        }
        
        .footer-bottom {
            border-top: 1px solid rgba(255,255,255,0.1);
            padding-top: 30px;
            text-align: center;
            color: #cbd5e1;
        }
        
        /* Search section */
        .search-section {
            padding: 80px 50px;
            background-color: #f8fafc;
            width: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        
        .search-form {
            max-width: 800px;
            margin: 40px auto 0;
            background-color: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        }
        
        .search-row {
            display: flex;
            gap: 20px;
            margin-bottom: 20px;
        }
        
        .search-input {
            flex: 1;
            padding: 12px 15px;
            border: 1px solid #e2e8f0;
            border-radius: 6px;
            font-size: 16px;
        }
        
        .search-button {
            background-color: #0d9488;
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 6px;
            font-weight: 600;
            cursor: pointer;
            transition: background-color 0.3s;
        }
        
        .search-button:hover {
            background-color: #0f766e;
        }
        
        /* Streamlit adjustments */
        .stApp {
            margin-top: 0 !important;
            padding-top: 0 !important;
        }
        
        div[data-testid="stVerticalBlock"] {
            gap: 0 !important;
        }
        
        .element-container {
            margin-top: 0 !important;
            padding-top: 0 !important;
        }
        
        /* Full width sections */
        .full-width {
            width: 100vw;
            position: relative;
            left: 50%;
            right: 50%;
            margin-left: -50vw;
            margin-right: -50vw;
        }
        
        /* Improved header buttons */
        .header-btn {
            padding: 8px 16px;
            border-radius: 6px;
            font-weight: 500;
            font-size: 14px;
            cursor: pointer;
            transition: all 0.3s;
            border: none;
            background: none;
            color: #334155;
        }
        
        .header-btn:hover {
            background-color: #f1f5f9;
            color: #0d9488;
        }
        
        .header-btn-primary {
            background-color: #0d9488;
            color: white;
        }
        
        .header-btn-primary:hover {
            background-color: #0f766e;
            color: white;
        }
        
        .header-btn-outline {
            border: 1px solid #e2e8f0;
        }
        
        .header-btn-outline:hover {
            border-color: #0d9488;
        }
        
        /* Improved hero buttons */
        .hero-btn {
            padding: 15px 30px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 16px;
            cursor: pointer;
            transition: all 0.3s;
            border: none;
            text-decoration: none;
            display: inline-block;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .hero-btn-primary {
            background-color: #0d9488;
            color: white;
        }
        
        .hero-btn-primary:hover {
            background-color: #0f766e;
            transform: translateY(-2px);
            box-shadow: 0 6px 8px rgba(0,0,0,0.15);
        }
        
        .hero-btn-secondary {
            background-color: white;
            color: #0d9488;
            border: 1px solid #0d9488;
        }
        
        .hero-btn-secondary:hover {
            background-color: #f0fdfa;
            transform: translateY(-2px);
            box-shadow: 0 6px 8px rgba(0,0,0,0.15);
        }
        
        /* Style the CTA button */
        div[data-testid="stVerticalBlock"] > div > div > div > button[data-testid="baseButton-secondary"] {
            background-color: white;
            color: #0d9488;
            border: none;
            border-radius: 6px;
            font-weight: 600;
            font-size: 18px;
            padding: 15px 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            cursor: pointer;
            transition: transform 0.3s, box-shadow 0.3s;
            margin: 0 auto;
            display: block;
        }
        
        div[data-testid="stVerticalBlock"] > div > div > div > button[data-testid="baseButton-secondary"]:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 15px rgba(0,0,0,0.2);
        }
        
        /* Center the button container */
        .centered-button-container {
            display: flex;
            justify-content: center;
            width: 100%;
            margin-top: 30px;
        }
    </style>
    """
    
    st.markdown(hide_streamlit_style, unsafe_allow_html=True)
    
    # Add space at the top
    st.markdown('<div class="top-spacer"></div>', unsafe_allow_html=True)
    
    # Navigation Bar with improved buttons (now positioned below the top)
    col1, col2, col3 = st.columns([3, 4, 2])
    
    with col1:
        st.markdown("""
        <div style="display: flex; align-items: center;">
            <span style="font-size: 28px; font-weight: bold; color: #0d9488;">HealthHub</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        col_home, col_features, col_doctors, col_contact = st.columns(4)
        with col_home:
            if st.button("Home", key="nav_home", help="Go to Homepage"):
                set_page("home")
        with col_features:
            if st.button("Features", key="nav_features", help="Explore our features"):
                set_page("features")
        with col_doctors:
            if st.button("For Doctors", key="nav_doctors", help="Information for healthcare providers"):
                set_page("for_doctors")
        with col_contact:
            if st.button("Contact", key="nav_contact", help="Contact our support team"):
                set_page("contact")
    
    with col3:
        col_login, col_signup = st.columns(2)
        with col_login:
            if st.button("Login", key="nav_login", help="Sign in to your account"):
                set_page("login")
        with col_signup:
            if st.button("Sign Up", key="nav_signup", help="Create a new account"):
                set_page("register")
    
    # Hero Section with text on left and image on right
    st.markdown("""
    <section class="hero full-width">
        <div class="hero-content">
            <h1 class="hero-title">Transforming Healthcare Through Innovation</h1>
            <p class="hero-subtitle">
                HealthHub is a comprehensive digital healthcare platform that connects patients with healthcare providers, 
                streamlines appointments, manages medical records, and delivers quality care anytime, anywhere.
            </p>
            <div class="hero-buttons">
                <button class="hero-btn hero-btn-primary">📅 Book Appointment</button>
                <button class="hero-btn hero-btn-secondary">👨‍⚕️ Find Doctor</button>
                <button class="hero-btn hero-btn-secondary">🏥 Patient Portal</button>
            </div>
        </div>
        <div class="hero-image">
            <img src="https://images.unsplash.com/photo-1576091160550-2173dba999ef?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80" alt="Healthcare Professionals" style="width: 100%; height: auto;">
        </div>
    </section>
    """, unsafe_allow_html=True)
    
    # Features Section with centered text
    st.markdown("""
    <section class="features full-width">
        <h2 class="section-title">Comprehensive Healthcare Solutions</h2>
        <div class="features-grid">
            <div class="feature-card">
                <div class="feature-icon">📅</div>
                <h3 class="feature-title">Smart Scheduling</h3>
                <p class="feature-description">
                    Book, reschedule, or cancel appointments with ease. Receive timely reminders and reduce no-shows.
                </p>
            </div>
            <div class="feature-card">
                <div class="feature-icon">📋</div>
                <h3 class="feature-title">Electronic Health Records</h3>
                <p class="feature-description">
                    Securely access your complete medical history, test results, and prescriptions in one place.
                </p>
            </div>
            <div class="feature-card">
                <div class="feature-icon">💻</div>
                <h3 class="feature-title">Telemedicine</h3>
                <p class="feature-description">
                    Connect with healthcare providers through video consultations from the comfort of your home.
                </p>
            </div>
            <div class="feature-card">
                <div class="feature-icon">💊</div>
                <h3 class="feature-title">Prescription Management</h3>
                <p class="feature-description">
                    Request prescription refills, set medication reminders, and track your medication history.
                </p>
            </div>
        </div>
    </section>
    """, unsafe_allow_html=True)
    
    # About Section
    st.markdown("""
    <section class="about full-width">
        <div class="about-content">
            <div class="about-text">
                <h2 class="about-title">About HealthHub</h2>
                <p class="about-paragraph">
                    HealthHub was founded in 2020 with a mission to revolutionize healthcare delivery through technology. 
                    Our platform bridges the gap between patients and healthcare providers, making quality healthcare 
                    accessible to everyone, everywhere.
                </p>
                <p class="about-paragraph">
                    With over 200,000 patients and 5,000 healthcare providers across the country, HealthHub has become 
                    one of the fastest-growing digital health platforms. Our commitment to innovation, security, and 
                    patient-centric care drives everything we do.
                </p>
                <p class="about-paragraph">
                    Our team of healthcare professionals, technology experts, and patient advocates work tirelessly 
                    to ensure that HealthHub meets the evolving needs of modern healthcare delivery.
                </p>
            </div>
            <div class="about-image">
                <img src="https://images.unsplash.com/photo-1538108149393-fbbd81895907?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80" alt="Healthcare Team" style="width: 100%; height: auto;">
            </div>
        </div>
    </section>
    """, unsafe_allow_html=True)
    
    # Stats Section
    st.markdown("""
    <section class="stats full-width">
        <div class="stats-grid">
            <div class="stat-item">
                <div class="stat-number">200K+</div>
                <div class="stat-label">Active Patients</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">5,000+</div>
                <div class="stat-label">Healthcare Providers</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">98%</div>
                <div class="stat-label">Patient Satisfaction</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">24/7</div>
                <div class="stat-label">Support Available</div>
            </div>
        </div>
    </section>
    """, unsafe_allow_html=True)
    
    # Quick Appointment Search with centered text
    st.markdown("""
    <section class="search-section full-width">
        <h2 class="section-title">Find Your Healthcare Provider</h2>
        <p class="section-subtitle">
            Search for doctors by specialty, location, or availability and book your appointment in minutes.
        </p>
        <div class="search-form">
            <div class="search-row">
                <select class="search-input" id="specialty">
                    <option value="">Select Specialty</option>
                    <option value="cardiology">Cardiology</option>
                    <option value="dermatology">Dermatology</option>
                    <option value="pediatrics">Pediatrics</option>
                    <option value="orthopedics">Orthopedics</option>
                    <option value="general">General Practice</option>
                </select>
                <select class="search-input" id="location">
                    <option value="">Select Location</option>
                    <option value="downtown">Downtown Clinic</option>
                    <option value="westside">Westside Hospital</option>
                    <option value="north">North Medical Center</option>
                </select>
                <input type="date" class="search-input" id="date">
            </div>
            <button class="search-button" onclick="searchAppointments()">Search Appointments</button>
        </div>
    </section>
    """, unsafe_allow_html=True)
    
    # Testimonials Section
    st.markdown("""
    <section class="testimonials full-width">
        <h2 class="section-title">What Our Patients Say</h2>
        <div class="testimonials-grid">
            <div class="testimonial-card">
                <p class="testimonial-text">
                    "HealthHub has completely transformed how I manage my healthcare. Booking appointments is so easy, 
                    and I love that I can access all my medical records in one place. The telemedicine feature saved me 
                    multiple trips to the clinic!"
                </p>
                <div class="testimonial-author">
                    <div class="author-avatar">SJ</div>
                    <div class="author-info">
                        <div class="author-name">Sarah Johnson</div>
                        <div class="author-title">Patient since 2021</div>
                    </div>
                </div>
            </div>
            <div class="testimonial-card">
                <p class="testimonial-text">
                    "As a doctor, HealthHub has streamlined my practice significantly. I can manage appointments, 
                    access patient records, and conduct virtual visits all in one place. It's improved my efficiency 
                    and allowed me to focus more on patient care."
                </p>
                <div class="testimonial-author">
                    <div class="author-avatar">MT</div>
                    <div class="author-info">
                        <div class="author-name">Dr. Michael Torres</div>
                        <div class="author-title">Cardiologist</div>
                    </div>
                </div>
            </div>
            <div class="testimonial-card">
                <p class="testimonial-text">
                    "The prescription management feature is a game-changer! I never miss my medications now, 
                    and requesting refills is so simple. The appointment reminders have helped me stay on top of 
                    my healthcare needs."
                </p>
                <div class="testimonial-author">
                    <div class="author-avatar">PR</div>
                    <div class="author-info">
                        <div class="author-name">Priya Reddy</div>
                        <div class="author-title">Patient since 2020</div>
                    </div>
                </div>
            </div>
        </div>
    </section>
    """, unsafe_allow_html=True)
    
    # CTA Section with centered text and button perfectly centered under subtitle
    st.markdown("""
    <section class="cta full-width">
        <div class="cta-content">
            <h2 class="cta-title">Ready to Transform Your Healthcare Experience?</h2>
            <p class="cta-subtitle">
                Join thousands of patients and healthcare providers who trust HealthHub for their healthcare needs.
            </p>
            <div style='display: flex; justify-content: center; align-items: center; width: 100%; margin-top: 30px;'>
    """, unsafe_allow_html=True)
    if st.button("Get Started Today", key="cta_get_started", help="Create your account now"):
        set_page("register")
    st.markdown("""
            </div>
        </div>
    </section>
    """, unsafe_allow_html=True)
    
    # Add JavaScript for search functionality
    st.markdown("""
    <script>
    function searchAppointments() {
        const specialty = document.getElementById('specialty').value;
        const location = document.getElementById('location').value;
        const date = document.getElementById('date').value;
        
        if (!specialty || !location || !date) {
            alert('Please select specialty, location, and date');
            return;
        }
        
        // In a real application, this would perform a search
        alert(`Searching for ${specialty} appointments at ${location} on ${date}`);
    }
    </script>
    """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <footer class="footer full-width">
        <div class="footer-content">
            <div class="footer-column">
                <h3>Quick Links</h3>
                <ul class="footer-links">
                    <li><a href="#">About Us</a></li>
                    <li><a href="#">Our Services</a></li>
                    <li><a href="#">Find a Doctor</a></li>
                    <li><a href="#">Locations</a></li>
                    <li><a href="#">Patient Portal</a></li>
                </ul>
            </div>
            <div class="footer-column">
                <h3>For Patients</h3>
                <ul class="footer-links">
                    <li><a href="#">How It Works</a></li>
                    <li><a href="#">Patient Resources</a></li>
                    <li><a href="#">Insurance Information</a></li>
                    <li><a href="#">Billing & Payments</a></li>
                    <li><a href="#">FAQs</a></li>
                </ul>
            </div>
            <div class="footer-column">
                <h3>For Providers</h3>
                <ul class="footer-links">
                    <li><a href="#">Join Our Network</a></li>
                    <li><a href="#">Provider Resources</a></li>
                    <li><a href="#">Training & Support</a></li>
                    <li><a href="#">Clinical Integration</a></li>
                    <li><a href="#">Provider Portal</a></li>
                </ul>
            </div>
            <div class="footer-column">
                <h3>Contact Us</h3>
                <ul class="footer-links">
                    <li>info@healthhub.com</li>
                    <li>+1 (555) 123-4567</li>
                    <li>123 Healthcare Avenue</li>
                    <li>Medical City, MC 12345</li>
                    <li>Monday-Friday: 8AM-8PM</li>
                    <li>Saturday: 9AM-5PM</li>
                </ul>
            </div>
        </div>
        <div class="footer-bottom">
            <div style="display: flex; justify-content: space-between; flex-wrap: wrap;">
                <div>
                    <ul style="display: flex; list-style: none; gap: 20px; padding: 0;">
                        <li><a href="#" style="color: #cbd5e1;">Privacy Policy</a></li>
                        <li><a href="#" style="color: #cbd5e1;">Terms of Service</a></li>
                        <li><a href="#" style="color: #cbd5e1;">Accessibility</a></li>
                        <li><a href="#" style="color: #cbd5e1;">HIPAA Compliance</a></li>
                    </ul>
                </div>
                <div>
                    <p>© 2023 HealthHub. All rights reserved.</p>
                </div>
            </div>
        </div>
    </footer>
    """, unsafe_allow_html=True)
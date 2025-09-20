# find_doctor_page.py (updated)
import streamlit as st

def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()

def find_doctor_page():
    st.title("Find a Doctor")
    st.write("Search for healthcare providers by specialty, location, or name.")
    
    # Search form
    with st.form("search_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            specialty = st.selectbox("Specialty", ["All Specialties", "Cardiology", "Dermatology", "Pediatrics", "Orthopedics", "General Practice"])
        with col2:
            location = st.selectbox("Location", ["All Locations", "Downtown Clinic", "Westside Hospital", "North Medical Center"])
        with col3:
            name = st.text_input("Doctor Name")
        
        search_button = st.form_submit_button("Search")
    
    # Display search results (placeholder)
    if search_button:
        st.subheader("Search Results")
        
        # Placeholder doctor cards
        doctors = [
            {"name": "Dr. Kumar", "specialty": "Cardiology", "location": "Downtown Clinic", "rating": 4.8, "experience": "15 years"},
            {"name": "Dr. Smith", "specialty": "Dermatology", "location": "Westside Hospital", "rating": 4.7, "experience": "12 years"},
            {"name": "Dr. Johnson", "specialty": "Pediatrics", "location": "North Medical Center", "rating": 4.9, "experience": "10 years"},
            {"name": "Dr. Williams", "specialty": "Orthopedics", "location": "Downtown Clinic", "rating": 4.6, "experience": "18 years"}
        ]
        
        for doctor in doctors:
            with st.container():
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.write(f"### {doctor['name']}")
                    st.write(f"**Specialty:** {doctor['specialty']}")
                    st.write(f"**Location:** {doctor['location']}")
                    st.write(f"**Rating:** {'⭐' * int(doctor['rating'])} {doctor['rating']}")
                    st.write(f"**Experience:** {doctor['experience']}")
                with col2:
                    st.button("View Profile", key=f"view_{doctor['name']}")
                    st.button("Book Appointment", key=f"book_{doctor['name']}")
                st.divider()
    
    # Fixed back button to redirect to home page
    if st.button("← Back to Home", key="find_doctor_back"):
        set_page("home")
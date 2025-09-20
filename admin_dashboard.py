# admin_dashboard.py (enhanced with more features)
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

def get_connection():
    return sqlite3.connect('healthcare.db')

def admin_dashboard():
    st.title("Admin Dashboard")
    st.write("Welcome to the Admin Dashboard")
    
    # Get database connection
    conn = get_connection()
    
    # Display key metrics
    st.subheader("Key Metrics")
    
    # Total patients
    patients_count = conn.execute("SELECT COUNT(*) FROM patients").fetchone()[0]
    # Total doctors
    doctors_count = conn.execute("SELECT COUNT(*) FROM doctors").fetchone()[0]
    # Total nurses
    nurses_count = conn.execute("SELECT COUNT(*) FROM nurses").fetchone()[0]
    # Total appointments
    appointments_count = conn.execute("SELECT COUNT(*) FROM appointments").fetchone()[0]
    # Total billing
    total_billing = conn.execute("SELECT SUM(billing_amount) FROM appointments").fetchone()[0]
    # Active users
    active_users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Patients", patients_count)
    col2.metric("Total Doctors", doctors_count)
    col3.metric("Total Appointments", appointments_count)
    col4.metric("Total Billing", f"${total_billing:,.2f}" if total_billing else "$0.00")
    
    col5, col6 = st.columns(2)
    col5.metric("Total Nurses", nurses_count)
    col6.metric("Active Users", active_users)
    
    # Tabs for different admin functions
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["User Management", "Appointment Management", "Analytics", "System Settings", "Audit Logs"])
    
    with tab1:
        st.subheader("User Management")
        
        # User type selection
        user_type = st.selectbox("Select User Type", ["Patients", "Doctors", "Nurses", "All Users"])
        
        # Search functionality
        search_term = st.text_input("Search by name, email, or ID")
        
        # Get users based on selection
        if user_type == "Patients":
            if search_term:
                patients_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, p.dob, p.gender, p.phone, u.created_at
                FROM users u
                JOIN patients p ON u.id = p.user_id
                WHERE u.full_name LIKE ? OR u.email LIKE ? OR p.id LIKE ?
                ORDER BY u.created_at DESC
                """, conn, params=(f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
            else:
                patients_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, p.dob, p.gender, p.phone, u.created_at
                FROM users u
                JOIN patients p ON u.id = p.user_id
                ORDER BY u.created_at DESC
                """, conn)
            st.dataframe(patients_df)
            
            # Export option
            if st.button("Export Patients Data"):
                csv = patients_df.to_csv(index=False)
                st.download_button(
                    label="Download Patients Data as CSV",
                    data=csv,
                    file_name='patients_data.csv',
                    mime='text/csv',
                )
                
        elif user_type == "Doctors":
            if search_term:
                doctors_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, d.specialty, d.license_number, d.department, u.created_at
                FROM users u
                JOIN doctors d ON u.id = d.user_id
                WHERE u.full_name LIKE ? OR u.email LIKE ? OR d.id LIKE ?
                ORDER BY u.created_at DESC
                """, conn, params=(f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
            else:
                doctors_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, d.specialty, d.license_number, d.department, u.created_at
                FROM users u
                JOIN doctors d ON u.id = d.user_id
                ORDER BY u.created_at DESC
                """, conn)
            st.dataframe(doctors_df)
            
            # Export option
            if st.button("Export Doctors Data"):
                csv = doctors_df.to_csv(index=False)
                st.download_button(
                    label="Download Doctors Data as CSV",
                    data=csv,
                    file_name='doctors_data.csv',
                    mime='text/csv',
                )
                
        elif user_type == "Nurses":
            if search_term:
                nurses_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, n.license_number, n.department, u.created_at
                FROM users u
                JOIN nurses n ON u.id = n.user_id
                WHERE u.full_name LIKE ? OR u.email LIKE ? OR n.id LIKE ?
                ORDER BY u.created_at DESC
                """, conn, params=(f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
            else:
                nurses_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, n.license_number, n.department, u.created_at
                FROM users u
                JOIN nurses n ON u.id = n.user_id
                ORDER BY u.created_at DESC
                """, conn)
            st.dataframe(nurses_df)
            
            # Export option
            if st.button("Export Nurses Data"):
                csv = nurses_df.to_csv(index=False)
                st.download_button(
                    label="Download Nurses Data as CSV",
                    data=csv,
                    file_name='nurses_data.csv',
                    mime='text/csv',
                )
                
        else:  # All Users
            if search_term:
                all_users_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, u.role, u.full_name, u.created_at
                FROM users u
                WHERE u.full_name LIKE ? OR u.email LIKE ? OR u.id LIKE ?
                ORDER BY u.created_at DESC
                """, conn, params=(f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
            else:
                all_users_df = pd.read_sql("""
                SELECT u.id, u.username, u.email, u.role, u.full_name, u.created_at
                FROM users u
                ORDER BY u.created_at DESC
                """, conn)
            st.dataframe(all_users_df)
            
            # Export option
            if st.button("Export All Users Data"):
                csv = all_users_df.to_csv(index=False)
                st.download_button(
                    label="Download All Users Data as CSV",
                    data=csv,
                    file_name='all_users_data.csv',
                    mime='text/csv',
                )
        
        # User actions
        st.subheader("User Actions")
        action = st.selectbox("Select Action", ["Deactivate User", "Activate User", "Reset Password"])
        
        if action in ["Deactivate User", "Activate User"]:
            user_id = st.number_input("Enter User ID", min_value=1)
            if st.button(action):
                status = "inactive" if action == "Deactivate User" else "active"
                conn.execute("UPDATE users SET status = ? WHERE id = ?", (status, user_id))
                conn.commit()
                st.success(f"User {status} successfully!")
                
        elif action == "Reset Password":
            user_id = st.number_input("Enter User ID", min_value=1)
            new_password = st.text_input("New Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            
            if st.button("Reset Password"):
                if new_password == confirm_password:
                    hashed_password = hashlib.sha256(new_password.encode()).hexdigest()
                    conn.execute("UPDATE users SET password = ? WHERE id = ?", (hashed_password, user_id))
                    conn.commit()
                    st.success("Password reset successfully!")
                else:
                    st.error("Passwords do not match!")
    
    with tab2:
        st.subheader("Appointment Management")
        
        # Date range filter
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Start Date", value=datetime.now().date() - timedelta(days=30))
        with col2:
            end_date = st.date_input("End Date", value=datetime.now().date())
        
        # Status filter
        status_filter = st.selectbox("Filter by Status", ["All", "Scheduled", "Completed", "Cancelled", "No-show"])
        
        # Get appointments based on filters
        if status_filter == "All":
            appointments_df = pd.read_sql("""
            SELECT a.id, u1.full_name AS patient, u2.full_name AS doctor, 
                   a.appointment_date, a.status, a.reason, a.billing_amount
            FROM appointments a
            JOIN patients p ON a.patient_id = p.id
            JOIN users u1 ON p.user_id = u1.id
            JOIN doctors d ON a.doctor_id = d.id
            JOIN users u2 ON d.user_id = u2.id
            WHERE DATE(a.appointment_date) BETWEEN ? AND ?
            ORDER BY a.appointment_date DESC
            """, conn, params=(start_date, end_date))
        else:
            appointments_df = pd.read_sql("""
            SELECT a.id, u1.full_name AS patient, u2.full_name AS doctor, 
                   a.appointment_date, a.status, a.reason, a.billing_amount
            FROM appointments a
            JOIN patients p ON a.patient_id = p.id
            JOIN users u1 ON p.user_id = u1.id
            JOIN doctors d ON a.doctor_id = d.id
            JOIN users u2 ON d.user_id = u2.id
            WHERE DATE(a.appointment_date) BETWEEN ? AND ? AND a.status = ?
            ORDER BY a.appointment_date DESC
            """, conn, params=(start_date, end_date, status_filter))
        
        st.dataframe(appointments_df)
        
        # Export option
        if st.button("Export Appointments Data"):
            csv = appointments_df.to_csv(index=False)
            st.download_button(
                label="Download Appointments Data as CSV",
                data=csv,
                file_name='appointments_data.csv',
                mime='text/csv',
            )
        
        # Appointment actions
        st.subheader("Appointment Actions")
        action = st.selectbox("Select Action", ["Update Status", "Cancel Appointment"])
        
        if action == "Update Status":
            appointment_id = st.number_input("Enter Appointment ID", min_value=1)
            new_status = st.selectbox("New Status", ["Scheduled", "Completed", "Cancelled", "No-show"])
            
            if st.button("Update Status"):
                conn.execute("UPDATE appointments SET status = ? WHERE id = ?", (new_status, appointment_id))
                conn.commit()
                st.success("Appointment status updated successfully!")
                
        elif action == "Cancel Appointment":
            appointment_id = st.number_input("Enter Appointment ID", min_value=1)
            
            if st.button("Cancel Appointment"):
                conn.execute("UPDATE appointments SET status = 'Cancelled' WHERE id = ?", (appointment_id,))
                conn.commit()
                st.success("Appointment cancelled successfully!")
    
    with tab3:
        st.subheader("Analytics and Reports")
        
        # Analytics options
        analytics_option = st.selectbox("Select Analytics", [
            "Appointment Statistics", 
            "User Growth", 
            "Revenue Trends", 
            "Doctor Performance",
            "Patient Demographics"
        ])
        
        if analytics_option == "Appointment Statistics":
            # Appointments by status
            status_counts = pd.read_sql("""
            SELECT status, COUNT(*) as count
            FROM appointments
            GROUP BY status
            """, conn)
            
            fig_status = px.pie(status_counts, values='count', names='status', title='Appointments by Status')
            st.plotly_chart(fig_status, use_container_width=True)
            
            # Appointments by month
            monthly_counts = pd.read_sql("""
            SELECT strftime('%Y-%m', appointment_date) as month, COUNT(*) as count
            FROM appointments
            GROUP BY month
            ORDER BY month
            """, conn)
            
            fig_monthly = px.bar(monthly_counts, x='month', y='count', title='Appointments by Month')
            st.plotly_chart(fig_monthly, use_container_width=True)
            
        elif analytics_option == "User Growth":
            # User growth by role
            user_growth = pd.read_sql("""
            SELECT role, strftime('%Y-%m', created_at) as month, COUNT(*) as count
            FROM users
            GROUP BY role, month
            ORDER BY month
            """, conn)
            
            fig_growth = px.line(user_growth, x='month', y='count', color='role', title='User Growth by Role')
            st.plotly_chart(fig_growth, use_container_width=True)
            
        elif analytics_option == "Revenue Trends":
            # Revenue by month
            revenue_trends = pd.read_sql("""
            SELECT strftime('%Y-%m', appointment_date) as month, SUM(billing_amount) as revenue
            FROM appointments
            WHERE status = 'Completed'
            GROUP BY month
            ORDER BY month
            """, conn)
            
            fig_revenue = px.bar(revenue_trends, x='month', y='revenue', title='Monthly Revenue')
            st.plotly_chart(fig_revenue, use_container_width=True)
            
        elif analytics_option == "Doctor Performance":
            # Doctor performance
            doctor_performance = pd.read_sql("""
            SELECT u.full_name as doctor, d.specialty, COUNT(a.id) as appointments, 
                   SUM(CASE WHEN a.status = 'Completed' THEN 1 ELSE 0 END) as completed,
                   SUM(CASE WHEN a.status = 'No-show' THEN 1 ELSE 0 END) as no_shows
            FROM doctors d
            JOIN users u ON d.user_id = u.id
            LEFT JOIN appointments a ON d.id = a.doctor_id
            GROUP BY u.full_name, d.specialty
            ORDER BY appointments DESC
            """, conn)
            
            st.dataframe(doctor_performance)
            
            # Visualization
            fig_performance = px.bar(
                doctor_performance, 
                x='doctor', 
                y=['appointments', 'completed', 'no_shows'],
                title='Doctor Performance',
                barmode='group'
            )
            st.plotly_chart(fig_performance, use_container_width=True)
            
        elif analytics_option == "Patient Demographics":
            # Patient demographics
            patient_demo = pd.read_sql("""
            SELECT 
                COUNT(*) as total_patients,
                SUM(CASE WHEN gender = 'Male' THEN 1 ELSE 0 END) as male,
                SUM(CASE WHEN gender = 'Female' THEN 1 ELSE 0 END) as female,
                SUM(CASE WHEN gender = 'Other' THEN 1 ELSE 0 END) as other
            FROM patients
            """, conn)
            
            col1, col2 = st.columns(2)
            with col1:
                st.dataframe(patient_demo)
            
            with col2:
                # Gender distribution
                gender_data = pd.DataFrame({
                    'gender': ['Male', 'Female', 'Other'],
                    'count': [
                        patient_demo['male'].iloc[0],
                        patient_demo['female'].iloc[0],
                        patient_demo['other'].iloc[0]
                    ]
                })
                
                fig_gender = px.pie(gender_data, values='count', names='gender', title='Gender Distribution')
                st.plotly_chart(fig_gender, use_container_width=True)
            
            # Age distribution
            age_distribution = pd.read_sql("""
            SELECT 
                CASE 
                    WHEN CAST(strftime('%Y', 'now') as integer) - CAST(strftime('%Y', dob) as integer) < 18 THEN 'Under 18'
                    WHEN CAST(strftime('%Y', 'now') as integer) - CAST(strftime('%Y', dob) as integer) BETWEEN 18 AND 30 THEN '18-30'
                    WHEN CAST(strftime('%Y', 'now') as integer) - CAST(strftime('%Y', dob) as integer) BETWEEN 31 AND 50 THEN '31-50'
                    WHEN CAST(strftime('%Y', 'now') as integer) - CAST(strftime('%Y', dob) as integer) BETWEEN 51 AND 65 THEN '51-65'
                    ELSE 'Over 65'
                END as age_group,
                COUNT(*) as count
            FROM patients
            GROUP BY age_group
            ORDER BY age_group
            """, conn)
            
            fig_age = px.bar(age_distribution, x='age_group', y='count', title='Age Distribution')
            st.plotly_chart(fig_age, use_container_width=True)
        
        # Export analytics data
        if st.button("Export Analytics Data"):
            if analytics_option == "Appointment Statistics":
                csv = pd.concat([status_counts, monthly_counts]).to_csv(index=False)
                file_name = 'appointment_statistics.csv'
            elif analytics_option == "User Growth":
                csv = user_growth.to_csv(index=False)
                file_name = 'user_growth.csv'
            elif analytics_option == "Revenue Trends":
                csv = revenue_trends.to_csv(index=False)
                file_name = 'revenue_trends.csv'
            elif analytics_option == "Doctor Performance":
                csv = doctor_performance.to_csv(index=False)
                file_name = 'doctor_performance.csv'
            elif analytics_option == "Patient Demographics":
                csv = pd.concat([patient_demo, age_distribution]).to_csv(index=False)
                file_name = 'patient_demographics.csv'
            
            st.download_button(
                label=f"Download {file_name}",
                data=csv,
                file_name=file_name,
                mime='text/csv',
            )
    
    with tab4:
        st.subheader("System Settings")
        
        # System settings options
        settings_option = st.selectbox("Select Setting", [
            "General Settings", 
            "Email Notifications", 
            "Backup & Recovery",
            "Security Settings"
        ])
        
        if settings_option == "General Settings":
            st.write("### General System Configuration")
            
            # Form for general settings
            with st.form("general_settings"):
                system_name = st.text_input("System Name", value="HealthHub")
                admin_email = st.text_input("Admin Email", value="admin@healthhub.com")
                timezone = st.selectbox("Timezone", ["UTC", "EST", "PST", "CST"])
                date_format = st.selectbox("Date Format", ["YYYY-MM-DD", "DD/MM/YYYY", "MM/DD/YYYY"])
                
                if st.form_submit_button("Save Settings"):
                    # In a real application, these would be saved to a configuration table
                    st.success("Settings saved successfully!")
        
        elif settings_option == "Email Notifications":
            st.write("### Email Notification Settings")
            
            # Form for email settings
            with st.form("email_settings"):
                email_enabled = st.checkbox("Enable Email Notifications", value=True)
                smtp_server = st.text_input("SMTP Server", value="smtp.healthhub.com")
                smtp_port = st.number_input("SMTP Port", value=587)
                smtp_username = st.text_input("SMTP Username")
                smtp_password = st.text_input("SMTP Password", type="password")
                
                # Notification types
                st.write("Select which notifications to send:")
                appointment_reminders = st.checkbox("Appointment Reminders", value=True)
                new_user_welcome = st.checkbox("New User Welcome", value=True)
                password_reset = st.checkbox("Password Reset", value=True)
                system_alerts = st.checkbox("System Alerts", value=True)
                
                if st.form_submit_button("Save Email Settings"):
                    # In a real application, these would be saved to a configuration table
                    st.success("Email settings saved successfully!")
        
        elif settings_option == "Backup & Recovery":
            st.write("### Backup and Recovery Settings")
            
            # Form for backup settings
            with st.form("backup_settings"):
                auto_backup = st.checkbox("Enable Automatic Backups", value=True)
                backup_frequency = st.selectbox("Backup Frequency", ["Daily", "Weekly", "Monthly"])
                backup_time = st.time_input("Backup Time", value=datetime(2023, 1, 1, 2, 0).time())
                retention_days = st.number_input("Retention Period (days)", value=30, min_value=1)
                
                if st.form_submit_button("Save Backup Settings"):
                    # In a real application, these would be saved to a configuration table
                    st.success("Backup settings saved successfully!")
            
            # Manual backup option
            if st.button("Create Backup Now"):
                # In a real application, this would trigger a backup process
                st.success("Backup initiated successfully!")
        
        elif settings_option == "Security Settings":
            st.write("### Security Configuration")
            
            # Form for security settings
            with st.form("security_settings"):
                password_policy = st.selectbox("Password Policy", ["Medium", "Strong", "Very Strong"])
                session_timeout = st.number_input("Session Timeout (minutes)", value=30, min_value=5)
                max_login_attempts = st.number_input("Max Login Attempts", value=3, min_value=1)
                lockout_duration = st.number_input("Lockout Duration (minutes)", value=15, min_value=1)
                
                # Security features
                st.write("Enable security features:")
                two_factor_auth = st.checkbox("Two-Factor Authentication")
                login_notifications = st.checkbox("Login Notifications", value=True)
                ip_whitelist = st.checkbox("IP Whitelisting")
                
                if st.form_submit_button("Save Security Settings"):
                    # In a real application, these would be saved to a configuration table
                    st.success("Security settings saved successfully!")
    
    with tab5:
        st.subheader("Audit Logs")
        
        # Date range filter
        col1, col2 = st.columns(2)
        with col1:
            log_start_date = st.date_input("Start Date", value=datetime.now().date() - timedelta(days=7))
        with col2:
            log_end_date = st.date_input("End Date", value=datetime.now().date())
        
        # Log type filter
        log_type = st.selectbox("Log Type", ["All", "Login", "User Management", "Appointment Changes", "System Changes"])
        
        # Get audit logs based on filters
        if log_type == "All":
            audit_logs = pd.read_sql("""
            SELECT id, user_id, action, timestamp, details
            FROM audit_logs
            WHERE DATE(timestamp) BETWEEN ? AND ?
            ORDER BY timestamp DESC
            LIMIT 100
            """, conn, params=(log_start_date, log_end_date))
        else:
            audit_logs = pd.read_sql("""
            SELECT id, user_id, action, timestamp, details
            FROM audit_logs
            WHERE DATE(timestamp) BETWEEN ? AND ? AND action LIKE ?
            ORDER BY timestamp DESC
            LIMIT 100
            """, conn, params=(log_start_date, log_end_date, f"%{log_type}%"))
        
        st.dataframe(audit_logs)
        
        # Export logs
        if st.button("Export Audit Logs"):
            csv = audit_logs.to_csv(index=False)
            st.download_button(
                label="Download Audit Logs as CSV",
                data=csv,
                file_name='audit_logs.csv',
                mime='text/csv',
            )
        
        # Add new log entry (for demonstration)
        st.subheader("Add Log Entry (Demo)")
        with st.form("add_log_entry"):
            action = st.text_input("Action")
            details = st.text_area("Details")
            
            if st.form_submit_button("Add Log Entry"):
                # In a real application, this would be added to the audit_logs table
                st.success("Log entry added successfully!")
    
    conn.close()
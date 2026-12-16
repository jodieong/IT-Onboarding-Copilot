
import streamlit as st
import pandas as pd
from ai_assistant import troubleshoot, generate_escalation

from database import (
    initialize_database,
    get_customers,
    add_customer,
    update_customer_status,
    add_device,
    get_devices,
    update_device_status
)


st.set_page_config(
    page_title="IT Onboarding Copilot",
    page_icon="💻",
    layout="wide"
)

initialize_database()

# Sidebar
st.sidebar.title("💻 IT Onboarding Copilot")
st.sidebar.caption("Customer Success & IT Operations")


page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Customer Management",
        "AI Troubleshooting",
        "Device Inventory"
    ]
)


st.sidebar.divider()
st.sidebar.caption("AI-Powered IT Operations")


if page == "Dashboard":

    st.title("IT Onboarding Dashboard")
    st.caption("Monitor customer onboarding and progress.")

    customers = get_customers()

    total = len(customers)
    completed = sum(1 for c in customers if c[5] == "Completed")
    active = sum(1 for c in customers if c[5] == "In Progress")
    devices = sum(c[4] or 0 for c in customers)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Customers", total)
    col2.metric("In Progress", active)
    col3.metric("Completed", completed)
    col4.metric("Managed Devices", devices)

    st.divider()

    st.subheader("Device Deployment Overview")

    device_records = get_devices()

    total_devices = len(device_records)

    enrolled_devices = sum(
        1 for d in device_records if d[5] == "Enrolled"
    )

    pending_devices = sum(
        1 for d in device_records if d[5] == "Pending"
    )

    failed_devices = sum(
        1 for d in device_records if d[5] == "Failed"
    )

    installed_agents = sum(
        1 for d in device_records
        if d[6] in ["Installed", "Online", "Offline"]
    )

    online_agents = sum(
        1 for d in device_records if d[6] == "Online"
    )

    deployment_progress = (
        enrolled_devices / total_devices
        if total_devices > 0 else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Devices", total_devices)
    col2.metric("Enrolled", enrolled_devices)
    col3.metric("Pending", pending_devices)
    col4.metric("Failed", failed_devices)

    st.subheader("Overall Deployment Progress")

    st.progress(deployment_progress)

    st.write(
        f"**{deployment_progress * 100:.1f}%** of devices enrolled"
    )

    col1, col2 = st.columns(2)

    col1.metric("Agents Installed", installed_agents)
    col2.metric("Agents Online", online_agents)

    st.divider()

    st.subheader("Customer Onboarding Overview")

    if customers:
        df = pd.DataFrame(
            customers,
            columns=[
                "ID", "Company", "Contact", "Email",
                "Devices", "Status", "Start Date"
            ]
        )

        st.dataframe(df, width="stretch", hide_index=True)

    else:
        st.info(
            "No customers yet. Go to Customer Management "
            "to add your first customer."
        )


elif page == "Customer Management":

    st.title("Customer Management")
    st.caption("Register and manage customer onboarding.")

    with st.form("customer_form"):

        company = st.text_input("Company Name")
        contact = st.text_input("Contact Person")
        email = st.text_input("Email Address")
        devices = st.number_input(
            "Number of Devices",
            min_value=0,
            step=1
        )
        start_date = st.date_input("Onboarding Start Date")

        submitted = st.form_submit_button("Add Customer")

        if submitted:
            if company.strip() and contact.strip():
                add_customer(
                    company,
                    contact,
                    email,
                    devices,
                    str(start_date)
                )
                st.success("Customer added successfully!")
                st.rerun()
            else:
                st.error("Company name and contact person are required.")

          
elif page == "AI Troubleshooting":

    st.title("AI IT Troubleshooting Assistant")
    st.caption("Get initial troubleshooting guidance for common IT issues.")

    issue = st.text_area("Describe the IT issue:")

    if st.button("Troubleshoot"):
        if issue.strip():
            result = troubleshoot(issue)
            st.write(result)
        else:
            st.warning("Please describe the issue first.")


elif page == "Device Inventory":

    st.title("Device Inventory Management")
    st.caption("Register and monitor customer endpoint devices.")

    customers = get_customers()

    if customers:

        customer_options = {
            f"{c[1]} (ID: {c[0]})": c[0]
            for c in customers
        }

        st.subheader("Register New Device")

        with st.form("device_form"):

            selected_customer = st.selectbox(
                "Select Customer",
                list(customer_options.keys())
            )

            device_name = st.text_input("Device Name")
            serial_number = st.text_input("Serial Number")

            operating_system = st.selectbox(
                "Operating System",
                ["Windows 11", "Windows 10", "Windows Server",
                 "macOS", "Linux", "Other"]
            )

            submitted = st.form_submit_button("Register Device")

            if submitted:
                if device_name.strip():
                    add_device(
                        customer_options[selected_customer],
                        device_name,
                        serial_number,
                        operating_system
                    )
                    st.success("Device registered successfully!")
                    st.rerun()
                else:
                    st.error("Please enter a device name.")

        st.divider()
        st.subheader("Registered Devices")

        devices = get_devices()

        if devices:
            df = pd.DataFrame(
                devices,
                columns=[
                    "ID",
                    "Customer",
                    "Device Name",
                    "Serial Number",
                    "Operating System",
                    "Enrollment Status",
                    "Agent Status"
                ]
            )

            st.dataframe(df, width="stretch", hide_index=True)
            st.metric("Total Registered Devices", len(devices))

            st.divider()
            st.subheader("Update Device Status")

            device_options = {
                f"{d[2]} - {d[1]} (ID: {d[0]})": d[0]
                for d in devices
            }

            selected_device = st.selectbox(
                "Select Device",
                list(device_options.keys())
            )

            enrollment_status = st.selectbox(
                "Enrollment Status",
                ["Pending", "Enrolled", "Failed"]
            )

            agent_status = st.selectbox(
                "Endpoint Agent Status",
                ["Not Installed", "Installed", "Online", "Offline"]
            )

            if st.button("Update Device Status"):
                update_device_status(
                    device_options[selected_device],
                    enrollment_status,
                    agent_status
                )
                st.success("Device status updated successfully!")
                st.rerun()

        else:
            st.info("No devices registered yet.")

    else:
        st.warning("Please register a customer before adding devices.")
  
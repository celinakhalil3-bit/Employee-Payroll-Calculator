
import streamlit as st
import pandas as pd

from payroll_logic import calculate_payroll

# Page configuration
st.set_page_config(
    page_title="Employee Payroll Calculator",
    page_icon="💰",
    layout="wide"
)

# Main title
st.title("💰 Employee Payroll Calculator")

st.write(
    "Manage employee salaries and calculate net payroll."
)

st.divider()

# Store employees
if "employees" not in st.session_state:
    st.session_state.employees = []

# Employee input form
st.subheader("Add New Employee")

with st.form("employee_form"):

    name = st.text_input("Employee Name")

    col1, col2 = st.columns(2)

    with col1:
        basic = st.number_input(
            "Basic Salary (JD)",
            min_value=0.0,
            step=10.0
        )

        allowance = st.number_input(
            "Allowances (JD)",
            min_value=0.0,
            step=10.0
        )

    with col2:
        deduction = st.number_input(
            "Deductions (JD)",
            min_value=0.0,
            step=10.0
        )

    submitted = st.form_submit_button(
        "Add Employee",
        use_container_width=True
    )

    if submitted:

        if not name.strip():
            st.error("Please enter employee name.")

        else:

            employee = {
                "name": name,
                "basic": basic,
                "allowance": allowance,
                "deduction": deduction
            }

            st.session_state.employees.append(employee)

            st.success("Employee added successfully!")

st.divider()

# Payroll report
st.subheader("Payroll Report")

if st.session_state.employees:

    rows, total, average, highest_name, highest = (
        calculate_payroll(st.session_state.employees)
    )

    df = pd.DataFrame(rows)

    # Display employee table
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # Display statistics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Net Payroll",
        f"{total:.2f} JD"
    )

    col2.metric(
        "Average Net Salary",
        f"{average:.2f} JD"
    )

    col3.metric(
        "Highest Paid Employee",
        highest_name,
        f"{highest:.2f} JD"
    )

    # Download report
    csv = df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Download Payroll Report",
        data=csv,
        file_name="payroll_report.csv",
        mime="text/csv"
    )

    # Clear employees
    if st.button("Clear All Employees"):

        st.session_state.employees = []

        st.rerun()

else:

    st.info("No employees added yet.")

# Tax information
with st.expander("View Tax Brackets"):

    st.write("Up to 500 JD: 0%")
    st.write("501 - 1000 JD: 5%")
    st.write("1001 - 2000 JD: 10%")
    st.write("Above 2000 JD: 15%")

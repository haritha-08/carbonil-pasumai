
import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    create_tables,
    add_project,
    get_projects,
    get_project_count
)

# Initialize application
st.set_page_config(
    page_title="Carbonil Pasumai",
    page_icon="🌱",
    layout="wide"
)

# Initialize database
create_tables()

# Main heading
st.title("🌱 CARBONIL PASUMAI")
st.subheader(
    "AI-Driven Carbon Calculator & Blockchain Blue Carbon Registry"
)

st.markdown("""
A smart sustainability platform for carbon footprint calculation,
blue carbon monitoring, AI analysis and blockchain-based MRV.
""")

# Sidebar navigation
st.sidebar.title("Navigation")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Dashboard",
        "Carbon Calculator",
        "Blue Carbon Registry",
        "AI Carbon Analysis",
        "MRV Verification",
        "Carbon Credits"
    ]
)

st.divider()

# DASHBOARD
if menu == "Dashboard":

    st.header("Carbon Sustainability Dashboard")

    project_count = get_project_count()

    col1, col2, col3 = st.columns(3)

    col1.metric("Organizations", "0")
    col2.metric("Registered Projects", project_count)
    col3.metric("Carbon Credits", "0")

    st.subheader("Registered Blue Carbon Projects")

    projects = get_projects()

    if projects:
        df = pd.DataFrame(
            projects,
            columns=[
                "ID",
                "Project Name",
                "Location",
                "Ecosystem",
                "Area (Hectares)"
            ]
        )

        st.dataframe(df, use_container_width=True)

    else:
        st.info("No projects registered yet.")

# CARBON CALCULATOR
elif menu == "Carbon Calculator":

    st.header("Carbon Footprint Calculator")

    electricity = st.number_input(
        "Electricity Consumption (kWh)",
        min_value=0.0
    )

    fuel = st.number_input(
        "Fuel Consumption (litres)",
        min_value=0.0
    )

    if st.button("Calculate Carbon Footprint"):

        electricity_emission = electricity * 0.92
        fuel_emission = fuel * 2.68

        total_emission = (
            electricity_emission + fuel_emission
        )

        st.metric(
            "Total CO2 Emissions",
            f"{total_emission:.2f} kg CO2"
        )

        st.write(
            f"Electricity Emissions: {electricity_emission:.2f} kg CO2"
        )

        st.write(
            f"Fuel Emissions: {fuel_emission:.2f} kg CO2"
        )

# BLUE CARBON REGISTRY
elif menu == "Blue Carbon Registry":

    st.header("Blue Carbon Project Registration")

    with st.form("project_form"):

        project_name = st.text_input("Project Name")

        location = st.text_input("Project Location")

        ecosystem = st.selectbox(
            "Ecosystem Type",
            ["Mangrove", "Seagrass", "Salt Marsh"]
        )

        area = st.number_input(
            "Area (Hectares)",
            min_value=0.0
        )

        submit = st.form_submit_button("Register Project")

    if submit:

        if project_name.strip() and location.strip() and area > 0:

            add_project(
                project_name.strip(),
                location.strip(),
                ecosystem,
                area
            )

            st.success("Project registered successfully!")

            st.rerun()

        else:

            st.warning(
                "Please enter the project name, location and valid area."
            )

    st.subheader("Existing Projects")

    projects = get_projects()

    if projects:

        df = pd.DataFrame(
            projects,
            columns=[
                "ID",
                "Project Name",
                "Location",
                "Ecosystem",
                "Area (Hectares)"
            ]
        )

        st.dataframe(df, use_container_width=True)

    else:

        st.info("No projects available.")

# AI ANALYSIS
elif menu == "AI Carbon Analysis":

    st.header("AI-Based Carbon Analysis")

    st.info(
        "Machine learning-based emission prediction "
        "will be integrated in the next phase."
    )

# MRV VERIFICATION
elif menu == "MRV Verification":

    st.header("Measurement, Reporting and Verification")

    st.info(
        "Project monitoring and verification workflow "
        "will be developed in the next phase."
    )

# CARBON CREDITS
elif menu == "Carbon Credits":

    st.header("Carbon Credit Management")

    st.info(
        "Verified carbon credit tracking will be integrated "
        "in the next phase."
    )

st.divider()

st.caption(
    "Carbonil Pasumai | Sustainable Future | Net Zero 2070"
)

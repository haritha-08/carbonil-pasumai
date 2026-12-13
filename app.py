
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Carbonil Pasumai",
    page_icon="🌱",
    layout="wide"
)

# Application title
st.title("🌱 CARBONIL PASUMAI")
st.subheader(
    "AI-Driven Carbon Calculator & Blockchain Blue Carbon Registry"
)

st.markdown("""
Welcome to Carbonil Pasumai.

A smart sustainability platform for:
- Carbon footprint calculation
- Blue carbon ecosystem monitoring
- AI-based emission analysis
- Blockchain-based carbon registry
- Measurement, Reporting and Verification (MRV)
""")

st.divider()

# Sidebar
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

# Dashboard
if menu == "Dashboard":

    st.header("Carbon Sustainability Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Organizations", "0")
    col2.metric("Registered Projects", "0")
    col3.metric("Carbon Credits", "0")

    st.info("Register your first project to begin monitoring carbon impact.")

# Carbon Calculator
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

    electricity_emission = electricity * 0.92
    fuel_emission = fuel * 2.68

    total_emission = electricity_emission + fuel_emission

    if st.button("Calculate Carbon Footprint"):

        st.metric(
            "Total CO2 Emissions",
            f"{total_emission:.2f} kg CO2"
        )

        st.write("Electricity Emissions:", electricity_emission)
        st.write("Fuel Emissions:", fuel_emission)

# Blue Carbon Registry
elif menu == "Blue Carbon Registry":

    st.header("Blue Carbon Project Registration")

    project_name = st.text_input("Project Name")
    location = st.text_input("Project Location")

    ecosystem = st.selectbox(
        "Ecosystem Type",
        ["Mangrove", "Seagrass", "Salt Marsh"]
    )

    area = st.number_input(
        "Area (in hectares)",
        min_value=0.0
    )

    if st.button("Register Project"):
        if project_name and location and area > 0:
            st.success(f"Project '{project_name}' registered successfully!")
            st.write("Location:", location)
            st.write("Ecosystem:", ecosystem)
            st.write("Area:", area, "hectares")
        else:
            st.warning("Please enter all required project details.")

# AI Analysis
elif menu == "AI Carbon Analysis":

    st.header("AI-Based Carbon Analysis")

    st.write(
        "AI-powered emission prediction and sustainability recommendations "
        "will be integrated in the next development phase."
    )

# MRV Verification
elif menu == "MRV Verification":

    st.header("Measurement, Reporting and Verification")

    st.write("Track project measurements and verification records.")
    st.info("MRV verification workflow will be developed in the next phase.")

# Carbon Credits
elif menu == "Carbon Credits":

    st.header("Carbon Credit Management")

    st.write("Monitor estimated carbon credits and project status.")
    st.info("Verified carbon credit tracking will be integrated in a later phase.")

st.divider()

st.caption(
    "Carbonil Pasumai | Sustainable Future | Net Zero 2070"
)

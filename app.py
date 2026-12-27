import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date, timedelta

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="VoltSense AI",
    page_icon="⚡",
    layout="wide"
)

# ---------------- DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071321, #0b1d2c);
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #0c1b2a;
}
h1, h2, h3 { color: #e6f7ff; }
p, label, span { color: #cbd5e1; }
div[data-testid="stMetric"] {
    background: #142b3d;
    border: 1px solid #1d5261;
    padding: 18px;
    border-radius: 14px;
}
div[data-testid="stMetric"] label {
    color: #9fb9c8;
}
div[data-testid="stMetricValue"] {
    color: #36e0c1;
}
.stButton button {
    background: #12b8a6;
    color: #061522;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("⚡ VoltSense AI")
st.caption("SMART ENERGY INTELLIGENCE | TOWARDS A NET-ZERO FUTURE")
st.divider()

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚡ VoltSense AI")
st.sidebar.caption("Energy Intelligence Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Building Monitoring",
        "Household Energy",
        "Prepaid Tracker",
        "Solar Optimizer",
        "Net-Zero Analytics"
    ]
)

st.sidebar.divider()
st.sidebar.info("Demo mode: Data shown is simulated, not live meter data.")

# ---------------- DEMO DATA ----------------
np.random.seed(42)

days = pd.date_range(end=date.today(), periods=7)

buildings = ["Classrooms", "Laboratory", "Library"]

building_data = []
for day in days:
    for building in buildings:
        building_data.append({
            "Date": day,
            "Building": building,
            "Energy (kWh)": round(
                np.random.uniform(100, 300), 2
            )
        })

building_df = pd.DataFrame(building_data)

appliances = {
    "Air Conditioner": 4.5,
    "Refrigerator": 1.8,
    "Geyser": 2.5,
    "Lights & Fans": 2.0,
    "Other Devices": 1.2
}

household_df = pd.DataFrame({
    "Appliance": list(appliances.keys()),
    "Energy (kWh)": list(appliances.values())
})

total_building = building_df["Energy (kWh)"].sum()
daily_average = total_building / 7
peak_day = building_df.groupby("Date")["Energy (kWh)"].sum().idxmax()

# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.subheader("Energy Overview")
    st.write("A unified view of building and household energy intelligence.")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Building Consumption", f"{total_building:,.0f} kWh")
    c2.metric("Daily Average", f"{daily_average:,.1f} kWh")
    c3.metric("Buildings Monitored", "3")
    c4.metric("Household Usage", f"{household_df['Energy (kWh)'].sum():.1f} kWh")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Building Energy Consumption")
        daily = building_df.groupby("Date", as_index=False)["Energy (kWh)"].sum()
        fig = px.line(
            daily,
            x="Date",
            y="Energy (kWh)",
            markers=True,
            template="plotly_dark"
        )
        fig.update_traces(line_color="#20d9b5")
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Building-wise Comparison")
        comparison = building_df.groupby(
            "Building", as_index=False
        )["Energy (kWh)"].sum()

        fig = px.bar(
            comparison,
            x="Building",
            y="Energy (kWh)",
            color="Building",
            template="plotly_dark"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Household Appliance Consumption")
    fig = px.pie(
        household_df,
        names="Appliance",
        values="Energy (kWh)",
        hole=0.55,
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info("💡 Insight: Use the appliance and building pages to identify high-consumption areas.")

# ---------------- BUILDING MONITORING ----------------
elif page == "Building Monitoring":

    st.subheader("🏢 Building Energy Management")
    st.write("Monitor energy consumption across campus facilities.")

    selected = st.multiselect(
        "Select buildings",
        buildings,
        default=buildings
    )

    filtered = building_df[building_df["Building"].isin(selected)]

    fig = px.bar(
        filtered,
        x="Date",
        y="Energy (kWh)",
        color="Building",
        barmode="group",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Consumption Records")
    st.dataframe(filtered, use_container_width=True)

    st.subheader("Upload Your Energy Data")
    uploaded = st.file_uploader("Upload CSV file", type=["csv"])

    if uploaded:
        try:
            custom_df = pd.read_csv(uploaded)
            required = ["date", "hour", "building", "energy_kwh"]

            if all(col in custom_df.columns for col in required):
                st.success("CSV uploaded successfully!")
                st.dataframe(custom_df, use_container_width=True)
            else:
                st.error("CSV must contain: date, hour, building, energy_kwh")
        except Exception as e:
            st.error(f"Could not read CSV: {e}")

# ---------------- HOUSEHOLD ENERGY ----------------
elif page == "Household Energy":

    st.subheader("🏠 Household Energy Intelligence")
    st.write("Understand where electricity is being consumed at home.")

    total_home = household_df["Energy (kWh)"].sum()

    c1, c2 = st.columns(2)
    c1.metric("Total Daily Usage", f"{total_home:.1f} kWh")
    c2.metric("Estimated Daily Cost", f"₹{total_home * 7:.2f}")

    fig = px.bar(
        household_df,
        x="Appliance",
        y="Energy (kWh)",
        color="Appliance",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Appliance Usage Details")
    st.dataframe(household_df, use_container_width=True)

    st.caption("Illustrative appliance consumption values for demonstration.")

# ---------------- PREPAID TRACKER ----------------
elif page == "Prepaid Tracker":

    st.subheader("💳 Smart Prepaid Electricity Tracker")
    st.write("Estimate your remaining electricity balance.")

    balance = st.number_input(
        "Current prepaid balance (₹)",
        min_value=0.0,
        value=1000.0,
        step=100.0
    )

    tariff = st.number_input(
        "Electricity tariff (₹ per kWh)",
        min_value=0.1,
        value=7.0,
        step=0.5
    )

    daily_usage = st.number_input(
        "Average daily usage (kWh)",
        min_value=0.1,
        value=8.0,
        step=0.5
    )

    daily_cost = tariff * daily_usage
    remaining_days = balance / daily_cost

    c1, c2, c3 = st.columns(3)
    c1.metric("Daily Cost", f"₹{daily_cost:.2f}")
    c2.metric("Remaining Balance", f"₹{balance:.2f}")
    c3.metric("Estimated Days Left", f"{remaining_days:.1f}")

    if remaining_days <= 3:
        st.error("⚠️ Low balance warning! Consider recharging soon.")
    elif remaining_days <= 7:
        st.warning("Your balance may need attention soon.")
    else:
        st.success("Your estimated balance is sufficient.")

# ---------------- SOLAR OPTIMIZER ----------------
elif page == "Solar Optimizer":

    st.subheader("☀️ Solar Energy Optimizer")
    st.write("Explore how solar capacity could reduce electricity costs.")

    capacity = st.slider(
        "Proposed solar capacity (kW)",
        min_value=1,
        max_value=20,
        value=5
    )

    sunlight = st.slider(
        "Average effective sunlight (hours/day)",
        min_value=2,
        max_value=8,
        value=5
    )

    generation = capacity * sunlight * 0.8
    monthly_generation = generation * 30
    savings = monthly_generation * 7

    c1, c2, c3 = st.columns(3)
    c1.metric("Daily Solar Generation", f"{generation:.1f} kWh")
    c2.metric("Monthly Generation", f"{monthly_generation:.0f} kWh")
    c3.metric("Estimated Monthly Savings", f"₹{savings:,.0f}")

    st.info("Estimate assumes a performance factor of 80% and ₹7/kWh electricity tariff. Actual results depend on location, weather, system design and tariff.")

# ---------------- NET ZERO ANALYTICS ----------------
elif page == "Net-Zero Analytics":

    st.subheader("🌱 Net-Zero & Carbon Analytics")
    st.write("Estimate emissions associated with electricity consumption.")

    consumption = st.number_input(
        "Electricity consumption (kWh)",
        min_value=0.0,
        value=500.0,
        step=50.0
    )

    emission_factor = st.number_input(
        "Emission factor (kg CO₂ per kWh)",
        min_value=0.0,
        value=0.7,
        step=0.05
    )

    reduction = st.slider(
        "Target energy reduction (%)",
        min_value=0,
        max_value=50,
        value=15
    )

    emissions = consumption * emission_factor
    avoided = emissions * reduction / 100

    c1, c2, c3 = st.columns(3)
    c1.metric("Estimated Emissions", f"{emissions:.1f} kg CO₂")
    c2.metric("Potential Avoided Emissions", f"{avoided:.1f} kg CO₂")
    c3.metric("Target Reduction", f"{reduction}%")

    st.progress(reduction / 100)

    st.success(
        f"Achieving the selected reduction could avoid approximately "
        f"{avoided:.1f} kg CO₂ for this consumption period."
    )

    st.caption("Emission factor is an illustrative input. Use an appropriate official grid emission factor for real reporting.")

# ---------------- FOOTER ----------------
st.divider()
st.caption("VoltSense AI | Smart Energy Intelligence for a Sustainable Future")


import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date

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
h1, h2, h3 {
    color: #e6f7ff;
}
p, label, span {
    color: #cbd5e1;
}
div[data-testid="stMetric"] {
    background: #142b3d;
    border: 1px solid #1d5261;
    padding: 18px;
    border-radius: 14px;
}
div[data-testid="stMetricValue"] {
    color: #36e0c1;
}
.stButton button {
    background: #12b8a6;
    color: #061522;
    border-radius: 8px;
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
        "AI Insights",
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
            "Energy (kWh)": round(np.random.uniform(100, 300), 2)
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
total_home = household_df["Energy (kWh)"].sum()

# ---------------- RECOMMENDATION ENGINE ----------------
def generate_recommendations(data, tariff=7.0):
    recommendations = []

    total = data["Energy (kWh)"].sum()

    if total > 0:
        for _, row in data.iterrows():
            appliance = row["Appliance"]
            usage = row["Energy (kWh)"]
            share = usage / total * 100

            if appliance == "Air Conditioner" and share >= 30:
                saving = usage * 0.15
                recommendations.append({
                    "category": "Cooling optimization",
                    "title": "Optimize air conditioner usage",
                    "description": (
                        f"Air conditioning accounts for {share:.1f}% "
                        "of household electricity consumption. "
                        "Try setting a moderate temperature and "
                        "cleaning the AC filters regularly."
                    ),
                    "saving": saving,
                    "priority": "High"
                })

            elif appliance == "Geyser" and share >= 15:
                saving = usage * 0.15
                recommendations.append({
                    "category": "Heating optimization",
                    "title": "Reduce geyser energy consumption",
                    "description": (
                        "Use the geyser only when needed and avoid "
                        "keeping it switched on continuously."
                    ),
                    "saving": saving,
                    "priority": "Medium"
                })

            elif appliance == "Lights & Fans" and share >= 15:
                saving = usage * 0.10
                recommendations.append({
                    "category": "Lighting optimization",
                    "title": "Improve lighting efficiency",
                    "description": (
                        "Switch off unused lights and fans. "
                        "Consider energy-efficient LED lighting."
                    ),
                    "saving": saving,
                    "priority": "Medium"
                })

            elif appliance == "Other Devices" and share >= 10:
                saving = usage * 0.10
                recommendations.append({
                    "category": "Standby optimization",
                    "title": "Reduce standby electricity usage",
                    "description": (
                        "Disconnect chargers and devices that are "
                        "not being used."
                    ),
                    "saving": saving,
                    "priority": "Low"
                })

    return recommendations


recommendations = generate_recommendations(household_df)

potential_saving = sum(
    item["saving"] for item in recommendations
)

potential_cost_saving = potential_saving * 7

# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.subheader("Energy Overview")
    st.write("A unified view of building and household energy intelligence.")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Building Consumption", f"{total_building:,.0f} kWh")
    c2.metric("Daily Average", f"{daily_average:,.1f} kWh")
    c3.metric("Buildings Monitored", "3")
    c4.metric("Household Usage", f"{total_home:.1f} kWh")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Building Energy Consumption")
        daily = building_df.groupby(
            "Date", as_index=False
        )["Energy (kWh)"].sum()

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

    st.info(
        "Explore AI Insights for automated energy-saving suggestions."
    )

# ---------------- AI INSIGHTS ----------------
elif page == "AI Insights":

    st.subheader("🧠 Intelligent Energy Insights")
    st.write(
        "VoltSense analyses appliance consumption and identifies "
        "potential opportunities to save electricity."
    )

    st.caption(
        "Recommendation engine: transparent, rule-based analysis "
        "of simulated demonstration data."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Daily Household Usage", f"{total_home:.1f} kWh")
    c2.metric("Potential Daily Savings", f"{potential_saving:.2f} kWh")
    c3.metric("Potential Daily Cost Savings", f"₹{potential_cost_saving:.2f}")

    st.divider()

    st.subheader("Your Energy Recommendations")

    if recommendations:

        for item in recommendations:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:
                    st.markdown(f"### 💡 {item['title']}")
                    st.write(item["description"])
                    st.caption(f"Category: {item['category']}")

                with col2:
                    if item["priority"] == "High":
                        st.error("HIGH PRIORITY")
                    elif item["priority"] == "Medium":
                        st.warning("MEDIUM PRIORITY")
                    else:
                        st.info("LOW PRIORITY")

                    st.metric(
                        "Possible saving",
                        f"{item['saving']:.2f} kWh/day"
                    )

        st.divider()
        st.subheader("Estimated Savings Potential")

        st.success(
            f"Following all these suggestions could save approximately "
            f"{potential_saving * 30:.1f} kWh per month and "
            f"₹{potential_cost_saving * 30:.0f} per month."
        )

    else:
        st.success(
            "No recommendations triggered by the current demo thresholds."
        )

    st.subheader("Appliance Consumption Analysis")

    analysis = household_df.copy()
    analysis["Share (%)"] = (
        analysis["Energy (kWh)"] / total_home * 100
    ).round(1)

    fig = px.bar(
        analysis,
        x="Appliance",
        y="Share (%)",
        color="Share (%)",
        color_continuous_scale="Teal",
        template="plotly_dark",
        title="Share of Household Electricity Consumption"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(analysis, use_container_width=True)

    st.caption(
        "Savings are illustrative estimates based on assumed "
        "reduction percentages, not guaranteed results."
    )

# ---------------- BUILDING MONITORING ----------------
elif page == "Building Monitoring":

    st.subheader("🏢 Building Energy Management")
    st.write("Monitor energy consumption across campus facilities.")

    selected = st.multiselect(
        "Select buildings",
        buildings,
        default=buildings
    )

    filtered = building_df[
        building_df["Building"].isin(selected)
    ]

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

    uploaded = st.file_uploader(
        "Upload CSV file",
        type=["csv"]
    )

    if uploaded:
        try:
            custom_df = pd.read_csv(uploaded)
            required = ["date", "hour", "building", "energy_kwh"]

            if all(col in custom_df.columns for col in required):
                st.success("CSV uploaded successfully!")
                st.dataframe(custom_df, use_container_width=True)
            else:
                st.error(
                    "CSV must contain: date, hour, building, energy_kwh"
                )

        except Exception as e:
            st.error(f"Could not read CSV: {e}")

# ---------------- HOUSEHOLD ENERGY ----------------
elif page == "Household Energy":

    st.subheader("🏠 Household Energy Intelligence")
    st.write("Understand where electricity is being consumed at home.")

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

    st.caption("Illustrative appliance consumption values.")

# ---------------- PREPAID TRACKER ----------------
elif page == "Prepaid Tracker":

    st.subheader("💳 Smart Prepaid Electricity Tracker")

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
        st.error("⚠️ Low balance warning! Recharge soon.")
    elif remaining_days <= 7:
        st.warning("Your balance may need attention soon.")
    else:
        st.success("Your estimated balance is sufficient.")

# ---------------- SOLAR OPTIMIZER ----------------
elif page == "Solar Optimizer":

    st.subheader("☀️ Solar Energy Optimizer")

    capacity = st.slider(
        "Proposed solar capacity (kW)",
        1, 20, 5
    )

    sunlight = st.slider(
        "Average effective sunlight (hours/day)",
        2, 8, 5
    )

    generation = capacity * sunlight * 0.8
    monthly_generation = generation * 30
    savings = monthly_generation * 7

    c1, c2, c3 = st.columns(3)

    c1.metric("Daily Solar Generation", f"{generation:.1f} kWh")
    c2.metric("Monthly Generation", f"{monthly_generation:.0f} kWh")
    c3.metric("Estimated Monthly Savings", f"₹{savings:,.0f}")

    st.info(
        "Illustrative estimate using an 80% performance factor "
        "and ₹7/kWh tariff. Actual output depends on system design, "
        "weather and electricity tariff."
    )

# ---------------- NET ZERO ANALYTICS ----------------
elif page == "Net-Zero Analytics":

    st.subheader("🌱 Net-Zero & Carbon Analytics")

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
        0, 50, 15
    )

    emissions = consumption * emission_factor
    avoided = emissions * reduction / 100

    c1, c2, c3 = st.columns(3)

    c1.metric("Estimated Emissions", f"{emissions:.1f} kg CO₂")
    c2.metric("Potential Avoided Emissions", f"{avoided:.1f} kg CO₂")
    c3.metric("Target Reduction", f"{reduction}%")

    st.progress(reduction / 100)

    st.success(
        f"Achieving the selected reduction could avoid "
        f"approximately {avoided:.1f} kg CO₂."
    )

    st.caption(
        "Emission factor is illustrative. Use an appropriate "
        "official grid emission factor for real reporting."
    )

# ---------------- FOOTER ----------------
st.divider()
st.caption(
    "VoltSense AI | Smart Energy Intelligence for a Sustainable Future"
)



import streamlit as st # type: ignore
import pandas as pd # type: ignore
import numpy as np # type: ignore
import plotly.express as px # type: ignore
import plotly.graph_objects as go # type: ignore

st.set_page_config(
    page_title="WattWise | Smart Home",
    page_icon="⚡",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700;800&display=swap');

.stApp {
    background: #08111f;
    color: #eef5ff;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: #0b1727;
    border-right: 1px solid #26364a;
}

.hero {
    background: linear-gradient(120deg,#142941,#102036,#16404b);
    border: 1px solid #245365;
    border-radius: 22px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 35px;
    font-weight: 800;
}

.hero p {
    color: #b5c7dc;
    font-size: 15px;
}

.metric {
    background: linear-gradient(145deg,#14243a,#101c2d);
    border: 1px solid #293d53;
    border-radius: 17px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    color: #91a9c5;
    font-size: 12px;
    font-weight: 700;
}

.metric-value {
    color: #ffffff;
    font-size: 26px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-foot {
    color: #55e6a5;
    font-size: 12px;
}

div[data-testid="stTabs"] button {
    color: #a9bbd1;
    font-weight: 700;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #43d9e8;
}

.stButton button {
    background: linear-gradient(90deg,#159eaa,#247c91);
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.markdown("# ⚡ WATTWISE")
st.sidebar.caption("SMART HOME ENERGY LAB")
st.sidebar.divider()

st.sidebar.subheader("Simulation Settings")

days = st.sidebar.slider("Simulation Days", 7, 30, 30)
rate = st.sidebar.number_input(
    "Electricity Rate (PKR/unit)",
    min_value=1.0,
    value=65.0
)
variation = st.sidebar.slider(
    "Daily Usage Variation (%)", 0, 40, 10, 5
)
eco = st.sidebar.slider(
    "Energy Saving Reduction (%)", 0, 60, 20, 5
)
seed = st.sidebar.number_input(
    "Random Seed", 0, 99999, 42
)

st.sidebar.divider()
st.sidebar.subheader("Appliance Configuration")

defaults = [
    ("Air Conditioner", 1500, 6),
    ("Refrigerator", 150, 24),
    ("Fan", 75, 10),
    ("Lights (4)", 40, 6),
    ("Television", 100, 4),
    ("Washing Machine", 500, 1)
]

appliances = []

for name, power, hours in defaults:

    with st.sidebar.expander(name):

        p = st.number_input(
            "Power (Watts)",
            1, 5000, power,
            key="p_" + name
        )

        h = st.number_input(
            "Hours per day",
            0.0, 24.0, float(hours),
            step=0.5,
            key="h_" + name
        )

    appliances.append({
        "Appliance": name,
        "Power": p,
        "Hours": h
    })

df = pd.DataFrame(appliances)

# SIMULATION ENGINE

def simulate(data):

    rng = np.random.default_rng(int(seed))
    records = []

    for day in range(1, days + 1):

        for _, item in data.iterrows():

            factor = rng.uniform(
                1 - variation / 100,
                1 + variation / 100
            )

            normal_hours = np.clip(
                item["Hours"] * factor, 0, 24
            )

            eco_hours = normal_hours * (1 - eco / 100)

            normal_energy = (
                item["Power"] * normal_hours / 1000
            )

            eco_energy = (
                item["Power"] * eco_hours / 1000
            )

            records.append({
                "Day": day,
                "Appliance": item["Appliance"],
                "Normal kWh": normal_energy,
                "Eco kWh": eco_energy
            })

    detail = pd.DataFrame(records)

    daily = detail.groupby("Day", as_index=False)[
        ["Normal kWh", "Eco kWh"]
    ].sum()

    appliance = detail.groupby("Appliance", as_index=False)[
        ["Normal kWh", "Eco kWh"]
    ].sum()

    return detail, daily, appliance


detail, daily, appliance = simulate(df)

normal = detail["Normal kWh"].sum()
saving = detail["Eco kWh"].sum()

normal_bill = normal * rate
eco_bill = saving * rate

units_saved = normal - saving
money_saved = normal_bill - eco_bill

saving_percent = (
    units_saved / normal * 100 if normal else 0
)

# HERO SECTION

st.markdown(f"""
<div class="hero">
    <h1>⚡ Smart Home Energy Simulator</h1>
    <p>
    Intelligent household electricity monitoring,
    energy consumption simulation and cost analysis.
    </p>
    <p>● SYSTEM READY | {days} DAYS | PKR {rate}/UNIT</p>
</div>
""", unsafe_allow_html=True)

# KPI CARDS

st.subheader("Energy Overview")

cards = [
    ("NORMAL CONSUMPTION",
     f"{normal:.1f} kWh",
     "Regular household usage"),

    ("ENERGY SAVING MODE",
     f"{saving:.1f} kWh",
     "Reduced electricity usage"),

    ("BILL SAVINGS",
     f"PKR {money_saved:,.0f}",
     "Estimated money saved"),

    ("ENERGY REDUCED",
     f"{saving_percent:.1f}%",
     f"{units_saved:.1f} units saved")
]

columns = st.columns(4)

for col, (label, value, foot) in zip(columns, cards):

    col.markdown(f"""
    <div class="metric">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-foot">{foot}</div>
    </div>
    """, unsafe_allow_html=True)

# TABS

st.subheader("Simulation Analytics")

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "📈 Daily Trends",
    "⚡ Appliances",
    "📋 Data Records"
])

chart_layout = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#dce8f7"),
    margin=dict(l=20, r=20, t=50, b=25)
)

with tab1:

    st.markdown("### Normal vs Energy Saving")

    comparison = pd.DataFrame({
        "Scenario": ["Normal Usage", "Energy Saving"],
        "Energy": [normal, saving],
        "Cost": [normal_bill, eco_bill]
    })

    c1, c2 = st.columns(2)

    with c1:

        fig = px.bar(
            comparison,
            x="Scenario",
            y="Energy",
            color="Scenario",
            text_auto=".1f",
            color_discrete_sequence=[
                "#43d9e8", "#55e6a5"
            ],
            title="Electricity Consumption"
        )

        fig.update_layout(**chart_layout)
        st.plotly_chart(fig, use_container_width=True)

    with c2:

        fig = px.bar(
            comparison,
            x="Scenario",
            y="Cost",
            color="Scenario",
            text_auto=",.0f",
            color_discrete_sequence=[
                "#43d9e8", "#55e6a5"
            ],
            title="Estimated Electricity Bill"
        )

        fig.update_layout(**chart_layout)
        st.plotly_chart(fig, use_container_width=True)

    st.success(
        f"Your simulation saves {units_saved:.2f} kWh "
        f"and PKR {money_saved:,.0f}."
    )

with tab2:

    st.markdown("### Daily Electricity Consumption")

    trend = daily.melt(
        id_vars="Day",
        var_name="Scenario",
        value_name="Energy"
    )

    trend["Scenario"] = trend["Scenario"].replace({
        "Normal kWh": "Normal Usage",
        "Eco kWh": "Energy Saving"
    })

    fig = px.line(
        trend,
        x="Day",
        y="Energy",
        color="Scenario",
        markers=True,
        color_discrete_sequence=[
            "#43d9e8", "#55e6a5"
        ],
        title="Daily Energy Usage"
    )

    fig.update_layout(**chart_layout)

    st.plotly_chart(fig, use_container_width=True)

    a, b = st.columns(2)

    a.metric(
        "Normal Daily Average",
        f"{normal/days:.2f} kWh"
    )

    b.metric(
        "Saving Daily Average",
        f"{saving/days:.2f} kWh"
    )

with tab3:

    st.markdown("### Appliance Energy Analysis")

    ranked = appliance.sort_values(
        "Normal kWh", ascending=True
    )

    fig = go.Figure()

    fig.add_bar(
        y=ranked["Appliance"],
        x=ranked["Normal kWh"],
        name="Normal Usage",
        orientation="h",
        marker_color="#43d9e8"
    )

    fig.add_bar(
        y=ranked["Appliance"],
        x=ranked["Eco kWh"],
        name="Energy Saving",
        orientation="h",
        marker_color="#55e6a5"
    )

    fig.update_layout(
        **chart_layout,
        barmode="group",
        title="Consumption by Appliance",
        xaxis_title="Energy (kWh)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        appliance.sort_values(
            "Normal kWh", ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

with tab4:

    st.markdown("### Simulation Data Records")

    st.dataframe(
        detail.round(3),
        use_container_width=True,
        height=350
    )

    csv = detail.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download CSV",
        csv,
        "energy_simulation.csv",
        "text/csv"
    )

# MODEL INFORMATION

with st.expander("ℹ Simulation Formula and Explanation"):

    st.markdown("""
    **Energy Formula**

    Energy (kWh) = Power (W) × Hours ÷ 1000

    **Electricity Cost**

    Cost = Total Units × Electricity Rate

    **Scenario 1:** Normal household usage.

    **Scenario 2:** Reduced operating hours using
    the energy-saving percentage.

    Random variation represents changes in daily
    appliance usage.

    This is an educational simulation. Actual bills
    may include taxes, fixed charges and tariff slabs.
    """)

st.divider()

st.markdown(
    "<center>⚡ WATTWISE | SMART HOME ENERGY SIMULATOR</center>",
    unsafe_allow_html=True
)

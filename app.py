import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="PredictBESS",
    layout="wide"
)

# --------------------------
# STYLE
# --------------------------
st.markdown("""
<style>

.stApp{
    background-color:#FFFFFF;
}

section[data-testid="stSidebar"]{
    background-color:#F8FAFC;
}

div[data-testid="metric-container"]{
    background:#FFFFFF;
    border:1px solid #E5E7EB;
    border-radius:12px;
    padding:15px;
    box-shadow:0px 1px 6px rgba(0,0,0,0.08);
}

h1,h2,h3{
    color:#0F172A;
}

.block-container{
    padding-top:2rem;
}

</style>
""", unsafe_allow_html=True)
# --------------------------
# SIDEBAR
# --------------------------

st.sidebar.title("PredictBESS")

page = st.sidebar.radio(
    "",
    [
        "Dashboard",
        "Assets",
        "AI Planning",
        "BESS",
        "Revenue",
        "Reports"
    ]
)

# --------------------------
# DASHBOARD
# --------------------------

if page == "Dashboard":

    st.title("Dashboard")

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.metric(
            "Grid Stability",
            "87/100"
        )

    with col2:
        st.metric(
            "Remaining Life",
            "6.4 Years"
        )

    with col3:
        st.metric(
            "Battery Status",
            "Recommended"
        )

    with col4:
        st.metric(
            "Revenue Impact",
            "+13%"
        )

    st.markdown("---")

    st.subheader("AI Summary")

    st.info("""
AI detected a repowering opportunity within the next 18 months.

Battery integration is recommended to maximize asset value and support grid stability.
""")

# --------------------------
# ASSETS
# --------------------------

elif page == "Assets":

    st.title("Asset Overview")

    col1,col2 = st.columns(2)

    with col1:

        st.metric(
            "Asset Health",
            "91/100"
        )

        st.metric(
            "Installed Capacity",
            "120 MW"
        )

    with col2:

        st.metric(
            "Operational Status",
            "Active"
        )

        st.metric(
            "RUL",
            "6.4 Years"
        )

    st.markdown("---")

    health = pd.DataFrame({
        "Year":[2025,2026,2027,2028,2029,2030],
        "Health":[100,97,94,91,88,84]
    })

    fig = px.line(
        health,
        x="Year",
        y="Health"
    )

    fig.update_layout(
        template="plotly_dark",
        height=400
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# --------------------------
# AI PLANNING
# --------------------------

elif page == "AI Planning":

    st.title("AI Planning Engine")

    st.markdown("""
### Recommendation

**Segment Classification:** Segment 2

**Battery Size:** 20 MW / 40 MWh

**Installation Window:** 18 Months

**Expected ROI:** 3.6 Years

**Expected Revenue Increase:** 13%
""")

    st.markdown("---")

    st.subheader("Decision Factors")

    st.write("• Asset Age")
    st.write("• Revenue Opportunity")
    st.write("• Grid Weakness")
    st.write("• Repowering Schedule")

# --------------------------
# BESS
# --------------------------

elif page == "BESS":

    st.title("Battery Energy Storage System")

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.metric(
            "SOC",
            "74%"
        )

    with col2:
        st.metric(
            "SOH",
            "92%"
        )

    with col3:
        st.metric(
            "Cycles",
            "2,341"
        )

    with col4:
        st.metric(
            "Capacity",
            "40 MWh"
        )

    st.markdown("---")

    st.subheader("Grid Forming Status")

    st.write("Controller Status: Active")
    st.write("Virtual Inertia: Enabled")
    st.write("Frequency Support: Active")
    st.write("Voltage Support: Active")

# --------------------------
# REVENUE
# --------------------------

elif page == "Revenue":

    st.title("Revenue Simulation")

    revenue = pd.DataFrame({
        "Scenario":[
            "Without BESS",
            "With PredictBESS"
        ],
        "Revenue":[
            3.2,
            3.62
        ]
    })

    fig = px.bar(
        revenue,
        x="Scenario",
        y="Revenue"
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.metric(
        "Expected Revenue Increase",
        "+13%"
    )

# --------------------------
# REPORTS
# --------------------------

elif page == "Reports":

    st.title("Infrastructure Reports")

    st.write("Grid Compliance Report")
    st.write("Protection Coordination Study")
    st.write("Transformer Thermal Analysis")
    st.write("Harmonic Assessment")
    st.write("Connection Readiness Report")

    st.markdown("---")

    st.metric(
        "Overall Readiness Score",
        "84/100"
    )
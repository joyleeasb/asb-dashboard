import streamlit as st
import pandas as pd

st.title("ASB Growth Control Dashboard")

st.sidebar.header("Input Assumptions")

# Inputs
budget = st.sidebar.slider("Monthly Ad Budget (SGD)", 500, 10000, 2000, 100)
cpc = st.sidebar.slider("Average CPC (SGD)", 0.5, 5.0, 1.5, 0.1)
ctr = st.sidebar.slider("Click-Through Rate (%)", 0.5, 5.0, 1.8, 0.1)
landing_conversion = st.sidebar.slider("Landing Page Conversion (%)", 1.0, 30.0, 8.0, 0.5)
tour_conversion = st.sidebar.slider("Tour Booking Rate (%)", 5.0, 60.0, 25.0, 1.0)
close_rate = st.sidebar.slider("Tour → Tenant Conversion (%)", 5.0, 50.0, 20.0, 1.0)

# Core calculations
clicks = budget / cpc
impressions = clicks / (ctr / 100)
leads = clicks * (landing_conversion / 100)
tours = leads * (tour_conversion / 100)
tenants = tours * (close_rate / 100)

# Display metrics
st.subheader("Funnel Output")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Impressions", f"{int(impressions):,}")
col2.metric("Clicks", f"{int(clicks):,}")
col3.metric("Tours Booked", f"{int(tours):.1f}")
col4.metric("New Tenants", f"{tenants:.1f}")

# Funnel table
data = pd.DataFrame({
    "Stage": ["Impressions", "Clicks", "Leads", "Tours", "Tenants"],
    "Value": [impressions, clicks, leads, tours, tenants]
})

st.bar_chart(data.set_index("Stage"))

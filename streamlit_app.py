import streamlit as st
import datetime

st.title("🏄‍♂️ Surf School Dispatcher")

# --- DATA ---
locations = [
    {"name": "Pines / Atlas", "min_t": 1.1, "max_t": 1.8, "access": "Beach Rd"},
    {"name": "Second Reef", "min_t": 0.5, "max_t": 0.9, "access": "Fisher/Viewbank"},
    {"name": "Crunchies", "min_t": 1.0, "max_t": 1.4, "access": "Pt Leo"},
    {"name": "Honey Suckle Left", "min_t": 0.9, "max_t": 1.3, "access": "Fisher St"},
    {"name": "Honey Suckle", "min_t": 1.2, "max_t": 1.8, "access": "Fisher St"},
    {"name": "Little Noosa", "min_t": 1.1, "max_t": 1.5, "access": "Beach Rd"},
    {"name": "Little Norman", "min_t": 0.2, "max_t": 0.5, "access": "Fisher St"},
    {"name": "Cookos", "min_t": 1.5, "max_t": 1.8, "access": "Beach Rd"},
    {"name": "Trelors", "min_t": 0.1, "max_t": 0.9, "access": "Pt Leo"},
    {"name": "Dreamlands", "min_t": 1.2, "max_t": 1.8, "access": "Fisher St"}
]

# --- INPUTS ---
st.sidebar.header("1. Enter Forecast")
tide_start_plus_15 = st.sidebar.number_input("Tide Height at Start + 15m", value=1.4, step=0.1)
tide_end_minus_15 = st.sidebar.number_input("Tide Height at End - 15m", value=1.1, step=0.1)
wind_dir = st.sidebar.selectbox("Wind Direction", ["NW", "W", "SW", "S", "SE", "E"])

# --- SCORING ---
wind_scores = {"NW": 10, "W": 10, "SW": 7, "S": 4, "SE": 1, "E": 0}
score = wind_scores[wind_dir]

st.metric("Wind Quality", f"{score}/10")

# --- RESULTS ---
st.header("Recommended Spots")
found = False
for spot in locations:
    # Wetsuit Rule Check
    if (tide_start_plus_15 >= spot["min_t"] and tide_start_plus_15 <= spot["max_t"]) and \
       (tide_end_minus_15 >= spot["min_t"] and tide_end_minus_15 <= spot["max_t"]):
        st.success(f"**{spot['name']}** - Access via {spot['access']}")
        found = True

if not found:
    st.warning("No spots fit this tide window perfectly.")

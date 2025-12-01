import streamlit as st
import requests
import time

st.set_page_config(page_title="ESP32 Live Dashboard", page_icon="🔥", layout="wide")

st.title("🔥 Ultra Real-Time ESP32 Dashboard (200ms refresh)")

ESP32_IP = "http://192.168.0.243"   # CHANGE THIS TO YOUR ESP IP

# --- LED CONTROL ---
st.subheader("💡 LED Control")

col1, col2 = st.columns(2)

with col1:
    if st.button("Turn LED ON 🟢"):
        try:
            requests.get(f"{ESP32_IP}/on")
        except:
            st.error("ESP unreachable")

with col2:
    if st.button("Turn LED OFF 🔴"):
        try:
            requests.get(f"{ESP32_IP}/off")
        except:
            st.error("ESP unreachable")

# --- REAL-TIME DISPLAY ---
st.subheader("⚡ Live Temperature & Humidity (updates every 0.2 sec)")

temp_placeholder = st.empty()
hum_placeholder = st.empty()

# Real-time loop
while True:
    try:
        data = requests.get(f"{ESP32_IP}/temp").json()

        temp_placeholder.metric("Temperature (°C)", f"{data['temperature']}")
        hum_placeholder.metric("Humidity (%)", f"{data['humidity']}")

    except:
        temp_placeholder.error("❌ Lost connection to ESP32")
        hum_placeholder.write("")
        time.sleep(1)
        continue

    time.sleep(0.2)  # 200ms refresh

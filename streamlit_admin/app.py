import streamlit as st
import requests

# Backend API base URL
API_URL = "http://127.0.0.1:8000"

st.caption("Real-time queue monitoring with AI-based wait time prediction")
# ---- Queue Status ----
st.subheader("📊 Live Queue Status")
try:
    status = requests.get(f"{API_URL}/queue/status").json()
    queue_length = status.get("queue_length", 0)

    if queue_length == 0:
        st.info("Queue is currently empty")
    else:
        st.success(f"People in queue: {queue_length}")
except:
    st.error("Queue service not responding")

# ---- Prediction ----
st.subheader("⏳ AI Predicted Wait Time")
try:
    prediction = requests.get(f"{API_URL}/analytics/predict").json()
    predicted_time = prediction.get("predicted_wait_time_minutes", 0)

    st.metric("Predicted Wait Time (minutes)", predicted_time)
except:
    st.error("Prediction service unavailable")

# ---- Actions ----
st.subheader("⚙️ Queue Actions")

if st.button("➕ Join Queue"):
    res = requests.post(f"{API_URL}/queue/join").json()
    position = res.get("position", 0)

    st.success(f"Joined queue successfully!")
    st.info(f"Your position in queue: {position}")


if st.button("✅ Serve Next Customer"):
    res = requests.post(f"{API_URL}/queue/serve").json()
    st.success(res["message"])

import streamlit as st

# =========================
# Page Configuration
# =========================
st.set_page_config(
    page_title="Smart Queue Management System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# Session State Initialization
# =========================
if "queue" not in st.session_state:
    st.session_state.queue = []

if "served_count" not in st.session_state:
    st.session_state.served_count = 0

AVG_SERVICE_TIME = 4.5  # minutes (assumed / data-driven constant)

# =========================
# Sidebar (Admin Controls)
# =========================
st.sidebar.title("⚙️ Control Panel")
st.sidebar.markdown("Administrative queue operations")

if st.sidebar.button("▶️ Serve Next Customer"):
    if st.session_state.queue:
        served_customer = st.session_state.queue.pop(0)
        st.session_state.served_count += 1
        st.sidebar.success(f"Now serving: {served_customer}")
    else:
        st.sidebar.warning("Queue is empty")

st.sidebar.markdown("---")
st.sidebar.markdown("📌 **System Status**")
st.sidebar.write(f"Active Queue Size: {len(st.session_state.queue)}")
st.sidebar.write(f"Total Served: {st.session_state.served_count}")

# =========================
# Main Header
# =========================
st.markdown(
    """
    <h1 style='text-align: center;'>Smart Queue Management & Analytics</h1>
    <p style='text-align: center; color: grey;'>
    AI-assisted dashboard for managing service queues and operational efficiency
    </p>
    """,
    unsafe_allow_html=True
)

# =========================
# KPI Metrics Section
# =========================
st.subheader("📊 Live Service Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Customers in Queue", len(st.session_state.queue))
col2.metric("Customers Served", st.session_state.served_count)
col3.metric("Avg Service Time (min)", AVG_SERVICE_TIME)

# =========================
# Add Customer Section
# =========================
st.subheader("➕ Add Customer to Queue")

with st.container():
    col1, col2 = st.columns([3, 1])

    with col1:
        customer_name = st.text_input(
            "Customer Name",
            placeholder="Enter customer full name"
        )

    with col2:
        add_customer_btn = st.button(
            "Add to Queue",
            use_container_width=True
        )

if add_customer_btn:
    if customer_name.strip():
        st.session_state.queue.append(customer_name.strip())
        st.success(f"{customer_name} added to queue")
    else:
        st.warning("Please enter a valid customer name")

# =========================
# Queue Display Section
# =========================
st.subheader("📋 Current Queue Status")

if st.session_state.queue:
    for index, name in enumerate(st.session_state.queue, start=1):
        estimated_wait = round(index * AVG_SERVICE_TIME, 1)
        st.write(
            f"**#{index}** | {name} | ⏳ Estimated wait: **{estimated_wait} mins**"
        )
else:
    st.info("Queue is currently empty")

# =========================
# Load / Peak Detection
# =========================
queue_length = len(st.session_state.queue)

if queue_length >= 8:
    st.error("🔴 High Load Detected — Peak Service Hours")
elif queue_length >= 4:
    st.warning("🟡 Moderate Load — Monitor Queue Closely")
else:
    st.success("🟢 Low Load — Service Operating Smoothly")

# =========================
# Service Efficiency Analytics
# =========================
st.subheader("📈 Service Efficiency Analysis")

total_customers = st.session_state.served_count + len(st.session_state.queue)

if total_customers > 0:
    efficiency = round(
        (st.session_state.served_count / total_customers) * 100, 2
    )
else:
    efficiency = 0.0

col1, col2 = st.columns(2)
col1.metric("Service Efficiency (%)", efficiency)
col2.metric("Total Customers Today", total_customers)

# =========================
# Footer
# =========================
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:grey;'>"
    "Smart Queue Management System | Built with Python & Streamlit"
    "</p>",
    unsafe_allow_html=True
)

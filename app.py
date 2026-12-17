
import streamlit as st
from datetime import datetime, timezone

st.set_page_config(
    page_title="AURUMFX PRO Cloud",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: white;
}
h1, h2, h3 {
    color: #e5bd63;
}
div[data-testid="stMetric"] {
    background-color: #172338;
    padding: 18px;
    border: 1px solid #b99545;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ AURUMFX PRO")
st.subheader("Cloud Security Center")
st.caption("Online demonstration dashboard")
st.divider()

st.sidebar.title("AURUMFX PRO")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Wi-Fi Security", "Network Inventory", "About"]
)

if page == "Dashboard":
    st.header("Security Dashboard")
    st.info(
        "Cloud demonstration mode. "
        "This dashboard does not scan visitors' devices or networks."
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Project Status", "Online")
    col2.metric("Modules", "3")
    col3.metric("Mode", "Demo")

    st.divider()
    st.subheader("System Information")
    st.write("Project: AURUMFX PRO")
    st.write("Environment: Streamlit Cloud")
    st.write(
        "Last page load:",
        datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    )

elif page == "Wi-Fi Security":
    st.header("Wi-Fi Security")
    st.warning(
        "Live Wi-Fi scanning is available only in the local version "
        "with access to your own Wi-Fi adapter."
    )
    st.write("Cloud demo: No Wi-Fi scanning is performed.")

elif page == "Network Inventory":
    st.header("Network Inventory")
    st.warning(
        "Your laptop's local IP, MAC address and gateway "
        "cannot be collected by this cloud application."
    )
    st.write("Cloud demo: No network inventory is performed.")

elif page == "About":
    st.header("About AURUMFX PRO")
    st.write(
        "AURUMFX PRO is a network security learning and "
        "monitoring project."
    )
    st.write("Local version: Windows / Kali Linux WSL2")
    st.write("Cloud version: Streamlit Cloud")
    st.caption("Use security tools only on authorized systems.")
